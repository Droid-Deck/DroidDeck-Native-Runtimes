#!/usr/bin/env python3
"""Build one catalog entry locally and package only its declared ELF files."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import tarfile
import tempfile

if __package__:
    from .catalog import ROOT, CATALOG, validate
else:
    from catalog import ROOT, CATALOG, validate


def plan(data, app, game_dir=None, public=False):
    match = next((g for g in validate(data)["games"] if any(s["appid"] == app for s in g["steam"])), None)
    if not match or match["status"] == "candidate":
        raise ValueError(f"No Linux ARM64 recipe for Steam AppID {app}")
    spec = match["build"]
    if public and (match["status"] != "distributable" or spec["requires_local_game_files"]
                   or match["distribution"]["status"] != "approved"):
        raise ValueError("This recipe is not approved for distribution")
    if spec["requires_local_game_files"] and not game_dir:
        raise ValueError("Supply --game-dir with your original Steam installation")
    script = ROOT / "recipes" / app / "build.sh"
    if spec["recipe"] != script.relative_to(ROOT).as_posix() or not script.is_file():
        raise ValueError("Missing or misplaced recipe")
    return match, ["bash", str(script)] + ([str(game_dir.resolve(strict=True))] if spec["requires_local_game_files"] else [])


def package(directory, files, target):
    with target.open("xb") as output, gzip.GzipFile(filename="", fileobj=output, mode="wb", mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode="w|", format=tarfile.USTAR_FORMAT) as archive:
            for name in sorted(files):
                path = directory / name
                if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(directory.resolve()):
                    raise ValueError(f"Unexpected file: {name}")
                with path.open("rb") as stream:
                    header = stream.read(20)
                    if header[:6] != b"\x7fELF\x02\x01" or header[18:20] != b"\xb7\x00":
                        raise ValueError(f"Expected an ARM64 ELF: {name}")
                    stream.seek(0)
                    info = tarfile.TarInfo(name)
                    info.mode = 0o644 if name.startswith("lib/") else 0o755
                    info.size = path.stat().st_size
                    archive.addfile(info, stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("appid")
    parser.add_argument("--game-dir", type=Path)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    parser.add_argument("--public", action="store_true", help="require a reviewed, data-free build")
    args = parser.parse_args()
    entry, command = plan(json.loads(CATALOG.read_text()), args.appid, args.game_dir, args.public)
    args.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out) as tmp:
        build = Path(tmp).resolve() / "build"
        subprocess.run([*command, str(build)], check=True)
        name = f"{args.appid}-{entry['source']['commit'][:12]}-aarch64.tar.gz"
        asset = build.parent / name
        package(build, entry["build"]["files"], asset)
        with asset.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        asset.replace(args.out / name)
        print(f"{digest}  {name}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
