import json
import unittest

from tools.catalog import CATALOG, ROOT, validate
from tools.inventory import linux_name, render


class InventoryTest(unittest.TestCase):
    def test_arm64_linux_release_filter(self):
        for name in ("game-linux-arm64.zip", "engine_aarch64.deb", "port-aarch64.AppImage"):
            self.assertTrue(linux_name(name))
        for name in ("game-android-arm64.apk", "linux-arm64.zip.sha256", "arm64-darwin.zip",
                     "linux-arm64-symbols.tar.xz", "linux-x64.tar.gz"):
            self.assertFalse(linux_name(name))

    def test_current_coverage_and_import_evidence(self):
        data = json.loads((ROOT / "catalog/inventory.json").read_text(encoding="utf8"))
        catalog = validate(json.loads(CATALOG.read_text(encoding="utf8")))
        self.assertEqual(render(data, catalog), (ROOT / "catalog/coverage.md").read_text(encoding="utf8"))
        rows = {r["id"]: r for r in data["entries"]}
        self.assertEqual(len(rows), 427)
        for game in catalog["games"]:
            row = rows[game["catalog_id"]]
            if game["status"] != "importable":
                continue
            build = game["build"]
            asset, = [a for f in row["forks"] if f["repo"] == game["source"]["repository"]
                      and f["tag"] == game["source"]["tag"]
                      for a in f["linux_assets"] if a["name"] == build["asset"]]
            self.assertEqual(asset["digest"], "sha256:" + build["archive_sha256"])
            self.assertIn(build["archive_sha256"], (ROOT / build["recipe"]).read_text())
            self.assertIn(build["files"][0], [n.split("/")[-1] for n in asset["inspection"]])
