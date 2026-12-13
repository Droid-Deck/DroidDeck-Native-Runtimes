import copy
import json
import unittest

from tools.runtime import ROOT, compile_recipe, generate, read


class RuntimeTest(unittest.TestCase):
    def test_every_listing_and_port(self):
        current = generate()
        self.assertEqual(current, (ROOT / "catalog/runtime.json").read_text(encoding="utf8"))
        data = json.loads(current)
        self.assertEqual(len(data["listings"]), 427)
        ports = [p for g in data["listings"] for p in g["ports"]]
        self.assertEqual(len(ports), 478)
        self.assertEqual(sum(bool(p["sha256"]) for p in ports), 476)
        self.assertEqual(sum("package" in p for p in ports), 24)
        self.assertEqual({k for k, v in data["games"].items() if v["status"] == "enabled"},
                         {"10150", "584400"})
        self.assertEqual(len([p for p in ports if p["route"] == "Local SDL2 package"
                              and p.get("package")]), 23)

    def test_reject_wrong_pins_or_premature_promotion(self):
        raptor = json.loads((ROOT / "recipes/358360.json").read_text())
        hosts = {(h["id"], h["version"]): h for h in json.loads((ROOT / "hosts/index.json").read_text())}
        rows = {(r["id"], r["repo"], r["release"], r.get("sha256")): r for r in read("android-releases")}
        for path, value in [(("status",), "enabled"), (("runtime", "library"), "libSDL2.so"),
                            (("source", "asset"), "other.apk"), (("extract", 0, "to"), "../file"),
                            (("extract", 0, "sha256"), "a" * 64), (("saves", "strategy"), "mania-cache-seed")]:
            g = copy.deepcopy(raptor)
            record = g
            for key in path[:-1]:
                record = record[key]
            record[path[-1]] = value
            with self.assertRaises(ValueError, msg=str(path)):
                compile_recipe(g, {"raptor": ["358360"]}, hosts, rows)
