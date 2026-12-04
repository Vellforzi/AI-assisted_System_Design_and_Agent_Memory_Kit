"""Read-only reference oracle for updates to an existing managed file."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def classify(previous, local, incoming):
    if previous is None:
        return "unknown_origin"
    if local == incoming:
        return "unchanged" if local == previous else "converged"
    if local == previous:
        return "upstream_only"
    if incoming == previous:
        return "local_only"
    return "conflict"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("installed_file", type=Path)
    parser.add_argument("incoming_file", type=Path)
    parser.add_argument("--previous-sha256", help="Digest of the last successfully installed supplier bytes")
    args = parser.parse_args()
    previous = args.previous_sha256
    if previous is not None:
        if not re.fullmatch(r"[a-fA-F0-9]{64}", previous):
            parser.error("--previous-sha256 must contain exactly 64 hexadecimal characters")
        previous = previous.lower()
    try:
        local = hashlib.sha256(args.installed_file.read_bytes()).hexdigest()
        incoming = hashlib.sha256(args.incoming_file.read_bytes()).hexdigest()
    except OSError as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps({"path": str(args.installed_file), "state": classify(previous, local, incoming)}))


if __name__ == "__main__":
    main()
