"""Exercise the real patch and fail-closed guards without touching installed files."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import esphome

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("soil_compat", HERE / "apply_patch.py")
compat = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compat)
INSTALLED_HELPER = Path(esphome.__file__).parent / "components/zigbee/zigbee_helpers_esp32.c"


class PatchTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.site = Path(self.tmp.name).resolve()
        self.helper = self.site / "esphome/components/zigbee/zigbee_helpers_esp32.c"
        self.helper.parent.mkdir(parents=True)
        self.helper.write_bytes(INSTALLED_HELPER.read_bytes())
        digest = hashlib.sha256(self.helper.read_bytes()).hexdigest()
        if digest == compat.PATCHED_SHA256:
            subprocess.run(["git", "apply", "--reverse", "--unsafe-paths",
                            "--directory=" + str(self.site), str(HERE / "level-color-dispatch.patch")], check=True, cwd=self.site)
        self.assertEqual(hashlib.sha256(self.helper.read_bytes()).hexdigest(), compat.ORIGINAL_SHA256)
        self.addCleanup(patch.stopall)
        patch.object(compat.esphome, "__file__", str(self.site / "esphome/__init__.py")).start()
        self.metadata = SimpleNamespace(read_text=lambda _: json.dumps(
            {"vcs_info": {"commit_id": compat.UPSTREAM_REF}}))
        patch("importlib.metadata.distribution", return_value=self.metadata).start()
        patch.object(compat.sys, "prefix", str(self.site / "venv")).start()
        patch.object(compat.sys, "base_prefix", "/system-python").start()

    def test_apply_and_repeat(self):
        compat.main()
        self.assertEqual(hashlib.sha256(self.helper.read_bytes()).hexdigest(), compat.PATCHED_SHA256)
        compat.main()
        self.assertEqual(hashlib.sha256(self.helper.read_bytes()).hexdigest(), compat.PATCHED_SHA256)

    def test_apply_inside_git_checkout(self):
        subprocess.run(["git", "init", "--quiet", str(self.site)], check=True)
        nested = self.site / ".venv/lib/site-packages"
        helper = nested / "esphome/components/zigbee/zigbee_helpers_esp32.c"
        helper.parent.mkdir(parents=True)
        helper.write_bytes(self.helper.read_bytes())
        with patch.object(compat.esphome, "__file__", str(nested / "esphome/__init__.py")):
            compat.main()
        self.assertEqual(hashlib.sha256(helper.read_bytes()).hexdigest(), compat.PATCHED_SHA256)

    def test_unknown_source_unchanged(self):
        self.helper.write_text("unexpected source\n")
        with self.assertRaisesRegex(SystemExit, "Unexpected"):
            compat.main()
        self.assertEqual(self.helper.read_text(), "unexpected source\n")

    def test_wrong_revision_unchanged(self):
        before = self.helper.read_bytes()
        self.metadata.read_text = lambda _: json.dumps({"vcs_info": {"commit_id": "wrong"}})
        with self.assertRaisesRegex(SystemExit, "revision differs"):
            compat.main()
        self.assertEqual(self.helper.read_bytes(), before)

    def test_system_environment_unchanged(self):
        before = self.helper.read_bytes()
        with patch.object(compat.sys, "prefix", compat.sys.base_prefix):
            with self.assertRaisesRegex(SystemExit, "dedicated virtual"):
                compat.main()
        self.assertEqual(self.helper.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
