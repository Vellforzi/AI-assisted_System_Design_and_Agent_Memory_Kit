"""Black-box integrity checks in disposable Git repositories."""
from pathlib import Path
import hashlib
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools/generate_checksums.py"


class ChecksumTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.base = Path(scratch.name)
        self.repo = self.base / "source"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.name", "Checksum test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "core.autocrlf", "false")
        self.root = self.repo / "nested kit"
        self.root.mkdir()
        (self.root / ".gitattributes").write_bytes(b"/SHA256SUMS.txt text eol=lf\n*.bin -text\n")
        (self.root / "text.txt").write_bytes(b"first\nsecond\n")
        (self.root / "sample.bin").write_bytes(b"\x00\r\n\xff")
        self.git("add", ".")
        self.check("--write")
        self.git("add", ".")
        self.git("commit", "-qm", "reference")

    def git(self, *args):
        subprocess.run(["git", "-C", self.repo, *args], check=True, capture_output=True)

    def check(self, *args, root=None, status=0):
        result = subprocess.run([sys.executable, "-B", SCRIPT, "--root", root or self.root, *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        return result.stdout

    def test_same_revision_and_generation_for_both_checkout_modes(self):
        original = (self.root / "SHA256SUMS.txt").read_bytes()
        self.assertIn(hashlib.sha256(b"\x00\r\n\xff").hexdigest().encode(), original)
        for setting, eol in (("true", b"\r\n"), ("false", b"\n")):
            clone = self.base / setting
            self.git("clone", "-q", "--no-checkout", self.repo, clone)
            subprocess.run(["git", "-C", clone, "config", "core.autocrlf", setting], check=True)
            subprocess.run(["git", "-C", clone, "checkout", "-q", "HEAD"], check=True)
            kit = clone / self.root.name
            self.assertEqual((kit / "text.txt").read_bytes(), b"first" + eol + b"second" + eol)
            self.assertEqual((kit / "SHA256SUMS.txt").read_bytes(), original)
            self.check("--verify", "--revision", "HEAD", root=kit)
            self.check("--write", root=kit)
            self.assertEqual((kit / "SHA256SUMS.txt").read_bytes(), original)
            self.check(root=kit)

    def test_working_tree_text_binary_deletion_and_addition(self):
        for name, value in (("text.txt", b"fIrst\nsecond\n"), ("sample.bin", b"\x00\r\n\xfe"),
                            ("text.txt", None), ("new.txt", b"new")):
            with self.subTest(name=name, value=value):
                path = self.root / name
                original = path.read_bytes() if path.exists() else None
                if value is None:
                    path.unlink()
                else:
                    path.write_bytes(value)
                out = self.check("--verify", status=1)
                self.assertIn("Snapshot (index): passed", out)
                self.assertIn(name, out)
                self.check("--write", status=1)
                if original is None:
                    path.unlink()
                else:
                    path.write_bytes(original)

    def test_staged_file_requires_new_manifest(self):
        (self.root / "text.txt").write_bytes(b"replacement\n")
        self.git("add", ".")
        out = self.check(status=1)
        self.assertIn("Snapshot (index): FAILED", out)
        self.assertIn("Working tree: clean", out)
        self.assertIn("Working tree: changed", self.check("--revision", "HEAD", status=1))
        self.check("--write")
        self.git("add", ".")
        self.check()

    def test_manifest_tamper(self):
        (self.root / "SHA256SUMS.txt").write_bytes(b"false digest\n")
        self.assertIn("Working tree: changed", self.check(status=1))
        self.git("add", ".")
        self.assertIn("Snapshot (index): FAILED", self.check(status=1))


if __name__ == "__main__":
    unittest.main()
