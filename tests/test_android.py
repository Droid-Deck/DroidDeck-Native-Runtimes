import copy
from pathlib import Path
import tempfile
import unittest
import zipfile

from tools.android import plan
from tools.android_catalog import CAT, generate, read, validate
from tools.scan_android import inspect


class AndroidTest(unittest.TestCase):
    def test_abi_name_is_insufficient(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "release.apk"
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("lib/arm64-v8a/libmain.so", b"placeholder")
                z.writestr("assets/main.pck", b"data")
            row = inspect(path)
            self.assertEqual(row["abis"], ["arm64-v8a"])
            self.assertEqual(row["libraries"], {})
            self.assertEqual(row["asset_types"], ["pck"])

    def test_generated_files(self):
        for name, data in generate().items():
            self.assertEqual((CAT / name).read_text(encoding="utf8"), data)
        entries = read("android-index")
        self.assertEqual(len(entries), 427)
        apps = {e["id"]: e["steam"] for e in entries}
        self.assertEqual(apps["db:gothic-regoth-pc-windows"], ["65540"])
        self.assertEqual(apps["augustus"], apps["julius"])
        self.assertNotIn("augustus", {g["catalog_id"] for g in read("catalog")["games"]})
        packages = [p for e in entries for p in e["ports"] if p["route"] == "Local SDL2 package"]
        self.assertEqual(len(packages), 23)
        self.assertTrue(all(p["thor"] for p in packages))

    def test_missing_or_replaced_release(self):
        entries = read("inventory")["entries"]
        rows = read("android-releases")
        with self.assertRaises(ValueError):
            validate(entries, rows[:-1])
        rows[0]["sha256"] = "1234"
        with self.assertRaises(ValueError):
            validate(entries, rows)

    def test_package_boundaries(self):
        r = next(r for r in read("android-releases") if r["id"] == "raptor" and plan(r))
        name, deps = plan(r)
        self.assertIn(name, deps)
        self.assertNotIn("libSDL2.so", deps)
        for change in [{"id": "../outside"}, {"checksum_source": "local"}, {"sdl_checked": []}]:
            self.assertIsNone(plan(dict(r, **change)))
        for change in [{"jni": 1}, {"size": 2048}, {"entry": ["main"]},
                       {"needed": ["libSDL2.so", "libunknown.so"]},
                       {"android_calls": ["ANativeWindow_fromSurface"]},
                       {"missing_sdl": ["SDL_GetAndroidJNIEnv"]}]:
            test = copy.deepcopy(r)
            test["libraries"][name].update(change)
            self.assertIsNone(plan(test))
