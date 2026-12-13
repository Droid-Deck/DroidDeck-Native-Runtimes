"""Check a pinned upstream APK for ARM64 library candidates without loading them."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile


ANDROID = {"libc.so", "libdl.so", "libm.so", "liblog.so", "libandroid.so",
           "libOpenSLES.so", "libjnigraphics.so", "libaaudio.so"}


def classify(output):
    deps = sorted(set(re.findall(r"\(NEEDED\).*?\[([^]]+)\]", output)))
    flags = sorted(ANDROID.intersection(deps))
    if re.search(r"\b(Java_\w+|JNI_OnLoad)\b", output):
        flags.append("JNI")
    if not re.search(r"Machine:\s+AArch64\b", output):
        flags.append("wrong architecture")
    return {"needed": deps, "blockers": flags,
            "decision": "requires port" if flags else "manual review"}


def inspect(path, sha256):
    results = {}
    with path.open("rb") as apk, tempfile.TemporaryDirectory() as tmp:
        if hashlib.file_digest(apk, "sha256").hexdigest() != sha256.lower():
            raise ValueError("APK digest mismatch")
        with zipfile.ZipFile(apk) as archive:
            for info in archive.infolist():
                if not re.fullmatch(r"lib/arm64-v8a/[\w.+-]+\.so", info.filename):
                    continue
                if info.filename in results or info.file_size > 256 * 1024**2 or len(results) >= 128:
                    raise ValueError("duplicate or oversized library set")
                lib = Path(tmp) / "library.so"
                lib.write_bytes(archive.read(info))
                elf = subprocess.check_output(
                    ["readelf", "-Whd", "--dyn-syms", lib], timeout=30,
                    text=True, errors="replace", env=dict(os.environ, LC_ALL="C"))
                results[info.filename] = classify(elf)
    if not results:
        raise ValueError("no ARM64 libraries")
    return results


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("apk", type=Path)
    cli.add_argument("--sha256", required=True)
    args = cli.parse_args()
    print(json.dumps(inspect(args.apk, args.sha256), indent=2, sort_keys=True))
