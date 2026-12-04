import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ORACLE = Path(__file__).with_name("managed_update.py")


class ManagedUpdateTest(unittest.TestCase):
    def setUp(self):
        project = tempfile.TemporaryDirectory()
        self.addCleanup(project.cleanup)
        root = Path(project.name)
        self.source = root / "supplier.md"
        self.local = root / "installed.md"
        self.source.write_bytes(b"version one\r\n")
        shutil.copyfile(self.source, self.local)
        self.receipt = hashlib.sha256(self.local.read_bytes()).hexdigest()

    def preview(self, receipt):
        before = (self.source.read_bytes(), self.local.read_bytes())
        args = [sys.executable, str(ORACLE), str(self.local), str(self.source)]
        if receipt is not None:
            args.extend(["--previous-sha256", receipt])
        first = subprocess.check_output(args)
        self.assertEqual(first, subprocess.check_output(args))
        self.assertEqual(before, (self.source.read_bytes(), self.local.read_bytes()))
        return json.loads(first)["state"]

    def test_supplier_update(self):
        self.source.write_bytes(b"supplier update\n")
        self.assertEqual(self.preview(self.receipt), "upstream_only")
        # This fixture's policy accepts an upstream-only update.
        shutil.copyfile(self.source, self.local)
        new_receipt = hashlib.sha256(self.local.read_bytes()).hexdigest()
        self.assertEqual(self.preview(new_receipt), "unchanged")

    def test_owner_edit(self):
        self.local.write_bytes(b"project override\r\n")
        self.assertEqual(self.preview(self.receipt), "local_only")

    def test_conflict_detected_before_apply(self):
        self.local.write_bytes(b"project override\r\n")
        self.source.write_bytes(b"supplier update\n")
        self.assertEqual(self.preview(self.receipt), "conflict")
        # Example overwrite-with-backup policy. The oracle imposes no write policy.
        backup = self.local.with_suffix(".bak")
        shutil.copyfile(self.local, backup)
        shutil.copyfile(self.source, self.local)
        self.assertEqual(backup.read_bytes(), b"project override\r\n")
        self.assertEqual(self.preview(hashlib.sha256(self.local.read_bytes()).hexdigest()), "unchanged")

    def test_untracked_installation_has_unknown_origin(self):
        self.local.write_bytes(b"unknown origin")
        self.assertEqual(self.preview(None), "unknown_origin")

    def test_matching_local_and_incoming_edits_converge(self):
        self.local.write_bytes(b"same update")
        self.source.write_bytes(b"same update")
        self.assertEqual(self.preview(self.receipt), "converged")


if __name__ == "__main__":
    unittest.main()
