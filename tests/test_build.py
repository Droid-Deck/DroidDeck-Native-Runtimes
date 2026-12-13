import json
from pathlib import Path
import tarfile
import tempfile
import unittest

from tools.build import CATALOG, package, plan


class BuildTest(unittest.TestCase):
    def test_local_inputs_and_distribution_gate(self):
        data = json.loads(CATALOG.read_text())
        with self.assertRaisesRegex(ValueError, "approved"):
            plan(data, "10150", Path.cwd(), public=True)
        with self.assertRaisesRegex(ValueError, "game-dir"):
            plan(data, "10150")
        for app in ("0", "1812390"):
            with self.assertRaisesRegex(ValueError, "No Linux"):
                plan(data, app)
        self.assertEqual(plan(data, "10150", Path.cwd())[1][-1], str(Path.cwd()))
        self.assertEqual(len(plan(data, "517790")[1]), 2)
        with self.assertRaisesRegex(ValueError, "approved"):
            plan(data, "517790", public=True)

    def test_deterministic_package_excludes_data_and_rejects_non_arm64(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "game.dll").write_bytes(b"data")
            (root / "engine").write_bytes(b"\x7fELF\x02\x01" + bytes(12) + b"\xb7\x00")
            for name in ["a", "b"]:
                package(root, ["engine"], root / name)
            self.assertEqual((root / "a").read_bytes(), (root / "b").read_bytes())
            with tarfile.open(root / "a") as archive:
                self.assertEqual(archive.getnames(), ["engine"])
            with self.assertRaisesRegex(ValueError, "ARM64"):
                package(root, ["game.dll"], root / "c")
