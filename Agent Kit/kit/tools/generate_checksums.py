"""Generate or verify a SHA-256 manifest for the Kit's Git index or a revision."""
import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile


MANIFEST = "SHA256SUMS.txt"


def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args])


def included(name):
    path = PurePosixPath(name)
    return not ({"__pycache__", ".pytest_cache"} & set(path.parts)
                or path.suffix == ".pyc")


def list_objects(root, tree):
    if tree:
        listing = git(root, "ls-tree", "-rz", tree, "--", ".")
    else:
        listing = git(root, "ls-files", "--stage", "-z", "--", ".")
    objects = {}
    for row in listing.split(b"\0"):
        if not row:
            continue
        meta, raw_name = row.split(b"\t", 1)
        name = raw_name.decode("utf-8")
        if not included(name):
            continue
        if any(c in name for c in "\r\n\\"):
            raise ValueError(f"Unrepresentable manifest path: {name!r}")
        mode, second, third = meta.split()
        if not tree and third != b"0":
            raise ValueError(f"Unresolved index conflict: {name}")
        if mode not in (b"100644", b"100755", b"120000"):
            raise ValueError(f"Expected a Git blob: {name}")
        objects[name] = third if tree else second
    return objects


def render(root, objects):
    # One Git process; hash binary bytes including symlink targets without checkout filters.
    lines = []
    with subprocess.Popen(["git", "-C", root, "cat-file", "--batch"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as reader:
        try:
            for name, oid in sorted(objects.items()):
                if name == MANIFEST:
                    continue
                reader.stdin.write(oid + b"\n")
                reader.stdin.flush()
                header = reader.stdout.readline().split()
                if len(header) != 3 or header[:2] != [oid, b"blob"]:
                    raise ValueError(f"Missing Git blob for {name}")
                remaining = int(header[2])
                digest = hashlib.sha256()
                while remaining:
                    data = reader.stdout.read(min(remaining, 1024 * 1024))
                    if not data:
                        raise ValueError(f"Incomplete Git blob for {name}")
                    digest.update(data)
                    remaining -= len(data)
                if reader.stdout.read(1) != b"\n":
                    raise ValueError(f"Invalid Git response for {name}")
                lines.append(f"{digest.hexdigest()}  {name}\n")
        finally:
            reader.stdin.close()
    if reader.returncode:
        raise ValueError("git cat-file failed")
    return "".join(lines).encode("utf-8")


def workspace_changes(root, tree):
    base = [tree] if tree else []
    tracked = git(root, "diff", "--relative", "--no-ext-diff", "--no-renames",
                  "--name-only", "-z", *base, "--", ".")
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z", "--", ".")
    return sorted({name for raw in (tracked + untracked).split(b"\0") if raw
                   and included(name := os.fsdecode(raw))})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--revision", help="Verify the manifest committed in this Git revision")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="Write the index manifest to the working tree")
    mode.add_argument("--verify", action="store_true", help="Verify the snapshot and working tree (default)")
    args = parser.parse_args()
    if args.revision and args.write:
        parser.error("--write uses the index; --revision is for verification")
    root = args.root.resolve()
    tree = (git(root, "rev-parse", "--verify", "--end-of-options", args.revision + "^{tree}")
            .strip().decode("ascii") if args.revision else None)
    objects = list_objects(root, tree)
    if not any(path != MANIFEST for path in objects):
        raise ValueError("No package blobs found in the selected snapshot")
    expected = render(root, objects)
    changes = workspace_changes(root, tree)
    if args.write:
        pending = [name for name in changes if name != MANIFEST]
        if pending:
            print("Stage or resolve these package changes before generating:", *pending, sep="\n  ")
            return 1
        tmp = tempfile.NamedTemporaryFile(dir=root, delete=False)
        temporary = Path(tmp.name)
        try:
            with tmp:
                tmp.write(expected)
            temporary.chmod(0o644)
            temporary.replace(root / MANIFEST)
        finally:
            temporary.unlink(missing_ok=True)
        print(f"Wrote {len(expected.splitlines())} index entries. Stage {MANIFEST} to verify the index.")
        return 0
    stored = git(root, "cat-file", "blob", objects[MANIFEST].decode()) if MANIFEST in objects else None
    valid = stored == expected
    print(f"Snapshot ({args.revision or 'index'}): {'passed' if valid else 'FAILED'}")
    print(f"Working tree: {'changed' if changes else 'clean'}")
    for name in changes:
        print(f"  {name}")
    return 0 if valid and not changes else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"checksums: {error}")
