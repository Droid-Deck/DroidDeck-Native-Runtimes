import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from tools.inspect_apk import classify, inspect


class ApkTests(unittest.TestCase):
    def test_android(self):
        result = classify("Machine: AArch64\n(NEEDED) Shared library: [libandroid.so]\nJava_com_app_start")
        self.assertEqual(result["framework_dependencies"], ["libandroid.so"])
        self.assertEqual(result["decision"], "Android frontend or framework dependency")

    def test_no_automatic_approval(self):
        self.assertEqual(classify("Machine: AArch64")["decision"], "Bionic standalone candidate")
        self.assertEqual(classify("Machine: ARM")["decision"], "wrong architecture")

    def test_android_system_libc_is_not_a_blocker(self):
        result = classify("Machine: AArch64\n(NEEDED) Shared library: [libc.so]\n"
                          "(NEEDED) Shared library: [libdl.so]\n"
                          "(NEEDED) Shared library: [libm.so]")
        self.assertEqual(result["framework_dependencies"], [])
        self.assertEqual(result["decision"], "Bionic standalone candidate")

    def test_jni_export_marks_frontend(self):
        result = classify("Machine: AArch64\n  1: 000000 GLOBAL DEFAULT 12 JNI_OnLoad")
        self.assertEqual(result["jni_exports"], ["JNI_OnLoad"])
        self.assertEqual(result["decision"], "Android frontend or framework dependency")

    def test_game_logic_entrypoint(self):
        result = classify("Machine: AArch64\n  1: 000000 GLOBAL DEFAULT 12 LinkGameLogicDLL")
        self.assertEqual(result["entrypoint_exports"], ["LinkGameLogicDLL"])

    def test_sdl_entrypoint_and_jni_are_reported_separately(self):
        result = classify("Machine: AArch64\n"
                          "  1: 000000 GLOBAL DEFAULT 12 SDL_main\n"
                          "  2: 000000 GLOBAL DEFAULT 12 Java_com_example_Native_start")
        self.assertEqual(result["entrypoint_exports"], ["SDL_main"])
        self.assertEqual(result["jni_exports"], ["Java_com_example_Native_start"])

    def test_digest_and_abi(self):
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "test.apk"
            with zipfile.ZipFile(apk, "w") as z:
                z.writestr("lib/x86/libmain.so", b"")
            with self.assertRaisesRegex(ValueError, "digest mismatch"):
                inspect(apk, "0" * 64)
            with self.assertRaisesRegex(ValueError, "no ARM64"):
                inspect(apk, hashlib.sha256(apk.read_bytes()).hexdigest())

    def test_transitive_android_frontend_dependency(self):
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "test.apk"
            with zipfile.ZipFile(apk, "w") as z:
                z.writestr("lib/arm64-v8a/libSDL2.so", b"sdl")
                z.writestr("lib/arm64-v8a/libGame.so", b"game")

            def fake_readelf(command, **kwargs):
                if Path(command[-1]).read_bytes() == b"sdl":
                    return ("Machine: AArch64\n(NEEDED) Shared library: [libandroid.so]\n"
                            "  1: 000000 GLOBAL DEFAULT 12 JNI_OnLoad")
                return ("Machine: AArch64\n(NEEDED) Shared library: [libSDL2.so]")

            digest = hashlib.sha256(apk.read_bytes()).hexdigest()
            with patch("tools.inspect_apk.subprocess.check_output", side_effect=fake_readelf):
                result = inspect(apk, digest)
            game = result["lib/arm64-v8a/libGame.so"]
            self.assertEqual(game["apk_dependency_closure"], ["libSDL2.so"])
            self.assertEqual(game["dependency_jni_exports"], ["JNI_OnLoad"])
            self.assertEqual(game["entrypoint_exports"], [])
            self.assertEqual(game["jni_exports"], [])
            self.assertEqual(game["framework_dependencies"], ["libandroid.so"])
            self.assertEqual(game["decision"], "Android frontend or framework dependency")
