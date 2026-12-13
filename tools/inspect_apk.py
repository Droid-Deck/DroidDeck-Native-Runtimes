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


ANDROID_FRONTEND = {"libandroid.so", "libOpenSLES.so", "libjnigraphics.so",
                    "libaaudio.so", "libEGL.so", "libGLESv1_CM.so",
                    "libGLESv2.so", "libGLESv3.so", "libnativewindow.so"}
JNI_SYMBOLS = {"JNI_OnLoad", "JNI_OnUnload"}


def classify(output):
    deps = sorted(set(re.findall(r"\(NEEDED\).*?\[([^]]+)\]", output)))
    symbols = sorted(set(re.findall(
        r"\b(?:GLOBAL|WEAK)\s+DEFAULT\s+\d+\s+(\S+)", output)))
    jni = sorted(s for s in symbols if s in JNI_SYMBOLS or s.startswith("Java_"))
    entrypoints = sorted(s for s in symbols if s in {
        "JNI_OnLoad", "JNI_OnUnload", "SDL_main", "main",
        "ANativeActivity_onCreate", "android_main", "LinkGameLogicDLL",
        "app_dummy"})
    frontend = sorted(ANDROID_FRONTEND.intersection(deps))
    arm64 = bool(re.search(r"Machine:\s+AArch64\b", output))
    if not arm64:
        decision = "wrong architecture"
    elif frontend or jni:
        decision = "Android frontend or framework dependency"
    else:
        decision = "Bionic standalone candidate"
    return {"architecture": "AArch64" if arm64 else "other",
            "needed": deps, "framework_dependencies": frontend,
            "jni_exports": jni, "entrypoint_exports": entrypoints,
            "decision": decision}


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
    # APK-private libraries can hide Android frontend dependencies transitively.
    by_soname = {Path(name).name: value for name, value in results.items()}
    for value in results.values():
        pending = list(value["needed"])
        seen = set()
        frameworks = set(value["framework_dependencies"])
        jni = set(value["jni_exports"])
        while pending:
            soname = pending.pop()
            if soname in seen:
                continue
            seen.add(soname)
            dependency = by_soname.get(soname)
            if dependency:
                frameworks.update(dependency["framework_dependencies"])
                jni.update(dependency["jni_exports"])
                pending.extend(dependency["needed"])
        value["apk_dependency_closure"] = sorted(seen.intersection(by_soname))
        value["framework_dependencies"] = sorted(frameworks)
        value["dependency_jni_exports"] = sorted(jni.difference(value["jni_exports"]))
        if value["architecture"] == "AArch64" and (frameworks or jni):
            value["decision"] = "Android frontend or framework dependency"
    return results


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("apk", type=Path)
    cli.add_argument("--sha256", required=True)
    args = cli.parse_args()
    print(json.dumps(inspect(args.apk, args.sha256), indent=2, sort_keys=True))
