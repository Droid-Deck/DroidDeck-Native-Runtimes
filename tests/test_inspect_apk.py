import hashlib
from pathlib import Path
import tempfile
import unittest
import zipfile

from tools.inspect_apk import classify, inspect


class ApkTests(unittest.TestCase):
    def test_android(self):
        result = classify("Machine: AArch64\n(NEEDED) Shared library: [libandroid.so]\nJava_com_app_start")
        self.assertEqual(result["blockers"], ["libandroid.so", "JNI"])

    def test_no_automatic_approval(self):
        self.assertEqual(classify("Machine: AArch64")["decision"], "manual review")
        self.assertIn("wrong architecture", classify("Machine: ARM")["blockers"])

    def test_digest_and_abi(self):
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "test.apk"
            with zipfile.ZipFile(apk, "w") as z:
                z.writestr("lib/x86/libmain.so", b"")
            with self.assertRaisesRegex(ValueError, "digest mismatch"):
                inspect(apk, "0" * 64)
            with self.assertRaisesRegex(ValueError, "no ARM64"):
                inspect(apk, hashlib.sha256(apk.read_bytes()).hexdigest())
