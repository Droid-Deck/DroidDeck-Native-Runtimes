import copy
import json
import tempfile
import unittest
from pathlib import Path

from tools.catalog import CatalogError, CATALOG, make_index, validate


class RuntimeCatalogTest(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_curated_catalog_has_verified_steam_mappings_and_local_recipe(self):
        checked = validate(self.catalog)
        index = make_index(checked)
        self.assertGreaterEqual(len(index["games"]), 5)
        prototype, = [g for g in index["games"] if "10150" in g["steam_appids"]]
        self.assertEqual(prototype["status"], "buildable")
        self.assertEqual(prototype["build"]["recipe"], "recipes/10150/build.sh")
        self.assertTrue(prototype["build"]["requires_local_game_files"])
        self.assertEqual(prototype["distribution"]["status"], "local_only")
        self.assertLessEqual(
            {"10150", "584400", "517790", "1812390", "285330", "2310", "398000", "38450", "358360"},
            {appid for game in index["games"] for appid in game["steam_appids"]},
        )
        self.assertTrue(all(len(g["source"]["commit"]) in (40, 64) for g in index["games"]))

    def test_index_is_stable_and_preserves_source_build_recipe(self):
        first = json.dumps(make_index(self.catalog), sort_keys=True, indent=2)
        second = json.dumps(make_index(self.catalog), sort_keys=True, indent=2)
        self.assertEqual(first, second)
        self.assertIn('"recipe": "recipes/10150/build.sh"', first)
        self.assertNotIn("releases/download", first)
        self.assertNotIn(".apk", first)

    def test_metadata_matches_require_corresponding_steam_id(self):
        steam = next(g["steam"][0] for g in self.catalog["games"]
                     if g["steam"][0]["evidence"] == "steam_app_metadata")
        steam["metadata_url"] = "https://api.steamcmd.net/v1/info/0"
        with self.assertRaisesRegex(CatalogError, "metadata candidate"):
            validate(self.catalog)

    def test_candidate_cannot_claim_recipe_or_distribution(self):
        bad = copy.deepcopy(self.catalog)
        next(g for g in bad["games"] if g["status"] == "candidate")["build"] = {"recipe": "recipes/test/build.sh"}
        with self.assertRaisesRegex(CatalogError, "candidate cannot"):
            validate(bad)

    def test_recipe_path_must_be_relative_and_local_only(self):
        bad = copy.deepcopy(self.catalog)
        prototype = next(g for g in bad["games"] if g["id"] == "prototype")
        prototype["build"]["recipe"] = "../escape.sh"
        with self.assertRaisesRegex(CatalogError, "relative"):
            validate(bad)
        bad = copy.deepcopy(self.catalog)
        prototype = next(g for g in bad["games"] if g["id"] == "prototype")
        prototype["distribution"]["status"] = "approved"
        with self.assertRaisesRegex(CatalogError, "local_only"):
            validate(bad)

    def test_steam_mapping_requires_canonical_page_and_unique_appid(self):
        bad = copy.deepcopy(self.catalog)
        bad["games"][0]["steam"][0]["appid"] = "abc"
        with self.assertRaisesRegex(CatalogError, "decimal"):
            validate(bad)
        bad = copy.deepcopy(self.catalog)
        bad["games"][1]["steam"][0]["appid"] = "10150"
        with self.assertRaisesRegex(CatalogError, "duplicate Steam"):
            validate(bad)

    def test_cli_writes_deterministic_index(self):
        from tools.catalog import main

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "index.json"
            self.assertEqual(main(["--output", str(output)]), 0)
            first = output.read_bytes()
            self.assertEqual(main(["--output", str(output)]), 0)
            self.assertEqual(output.read_bytes(), first)


if __name__ == "__main__":
    unittest.main()
