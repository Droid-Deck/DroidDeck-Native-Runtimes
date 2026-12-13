#!/usr/bin/env python3
"""Validate the curated native-runtime catalog and write its Steam index."""

from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog" / "catalog.json"
STATUSES = {"candidate", "buildable", "importable", "distributable"}
SOURCE_TYPES = {"recomp", "decomp", "source-port", "android-port"}
COMMIT = re.compile(r"^[0-9a-f]{40}$")


class CatalogError(ValueError):
    pass


def validate(data: object) -> dict:
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise CatalogError("catalog schema_version must be 1")
    source = data.get("catalog_source")
    if not isinstance(source, dict) or source.get("url") != "https://recompa.app/index.json":
        raise CatalogError("catalog_source must identify the DroidDeck Recomps feed")
    games = data.get("games")
    if not isinstance(games, list) or not games:
        raise CatalogError("games must be a non-empty list")

    game_ids: set[str] = set()
    appids: set[str] = set()
    for game in games:
        if not isinstance(game, dict):
            raise CatalogError("each game must be an object")
        game_id = game.get("id")
        if not isinstance(game_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", game_id):
            raise CatalogError(f"invalid game id: {game_id!r}")
        if game_id in game_ids:
            raise CatalogError(f"duplicate game id: {game_id}")
        game_ids.add(game_id)
        if not isinstance(game.get("title"), str) or not game["title"].strip():
            raise CatalogError(f"{game_id}: title is required")
        if game.get("source_type") not in SOURCE_TYPES:
            raise CatalogError(f"{game_id}: unsupported source_type")
        source_ref = game.get("source")
        if not isinstance(source_ref, dict) or not re.fullmatch(r"[^/]+/[^/]+", str(source_ref.get("repository", ""))):
            raise CatalogError(f"{game_id}: source.repository must be owner/repository")
        if not isinstance(source_ref.get("tag"), str) or not source_ref["tag"]:
            raise CatalogError(f"{game_id}: source.tag must pin a release")
        commit = source_ref.get("commit")
        sha256_candidate = (game.get("status") == "candidate" and
                            re.fullmatch("[0-9a-f]{64}", str(commit)))
        if not isinstance(commit, str) or not (COMMIT.fullmatch(commit) or sha256_candidate):
            raise CatalogError(f"{game_id}: source.commit must pin a full Git object ID")
        if source_ref.get("url") != f"https://github.com/{source_ref['repository']}/tree/{source_ref['commit']}":
            raise CatalogError(f"{game_id}: source.url must point at its pinned commit")

        status = game.get("status")
        verified = game.get("verification")
        if verified not in {"unverified", "guest_usage", "guest_version", "guest_data_prompt",
                            "guest_graphics_init", "steam_gameplay"}:
            raise CatalogError(f"{game_id}: missing or unknown verification level")
        if status == "candidate" and verified != "unverified":
            raise CatalogError(f"{game_id}: candidate cannot claim a runtime test")
        if status not in STATUSES:
            raise CatalogError(f"{game_id}: unsupported status")
        build = game.get("build")
        distribution = game.get("distribution")
        if not isinstance(distribution, dict):
            raise CatalogError(f"{game_id}: distribution review is required")
        if status == "candidate" and build is not None:
            raise CatalogError(f"{game_id}: candidate cannot advertise a build recipe")
        if status in ("buildable", "importable"):
            if not isinstance(build, dict) or not build.get("recipe"):
                raise CatalogError(f"{game_id}: runtime needs a recipe")
            if status == "importable" and not re.fullmatch("[0-9a-f]{64}", str(build.get("archive_sha256", ""))):
                raise CatalogError(f"{game_id}: imported release needs a SHA-256")
            recipe = PurePosixPath(build["recipe"])
            if recipe.is_absolute() or ".." in recipe.parts or not isinstance(build.get("requires_local_game_files"), bool):
                raise CatalogError(f"{game_id}: recipe must be relative and declare game data requirements")
            if distribution.get("status") != "local_only":
                raise CatalogError(f"{game_id}: unapproved builds must be local_only")
        if status == "distributable":
            if not isinstance(build, dict) or distribution.get("status") != "approved":
                raise CatalogError(f"{game_id}: distributable requires a recipe and approved review")
        if status != "candidate":
            files = build.get("files")
            if (not isinstance(files, list) or not files or
                    not all(isinstance(f, str) and re.fullmatch(r"(?:lib/)?[a-zA-Z0-9_][a-zA-Z0-9_.-]*", f) for f in files)
                    or len(files) != len(set(files))):
                raise CatalogError(f"{game_id}: expected an explicit list of runtime files")
            if build.get("architecture") != "aarch64-linux-gnu":
                raise CatalogError(f"{game_id}: unsupported architecture")
            if status == "distributable" and build.get("requires_local_game_files") is not False:
                raise CatalogError(f"{game_id}: distribution must be data-free")

        steam = game.get("steam")
        if not isinstance(steam, list) or not steam:
            raise CatalogError(f"{game_id}: at least one verified Steam app is required")
        for item in steam:
            if not isinstance(item, dict):
                raise CatalogError(f"{game_id}: Steam mapping must be an object")
            appid = item.get("appid")
            if not isinstance(appid, str) or not appid.isdecimal():
                raise CatalogError(f"{game_id}: Steam AppID must be a decimal string")
            if appid in appids:
                raise CatalogError(f"duplicate Steam AppID: {appid}")
            appids.add(appid)
            if item.get("evidence") == "steam_app_metadata":
                if (status != "candidate" or not item.get("title")
                        or item.get("metadata_url") != f"https://api.steamcmd.net/v1/info/{appid}"
                        or item.get("store_url") != f"https://store.steampowered.com/app/{appid}/"):
                    raise CatalogError(f"{game_id}: invalid Steam metadata candidate")
            elif item.get("evidence") != "verified_store_page" or item.get("store_url") != f"https://store.steampowered.com/app/{appid}/{item.get('store_url', '').rstrip('/').split('/')[-1]}/":
                raise CatalogError(f"{game_id}: Steam mapping needs its canonical store page as evidence")
        if build and (build.get("recipe") != f"recipes/{steam[0]['appid']}/build.sh"
                      or not (ROOT / build["recipe"]).is_file()):
            raise CatalogError(f"{game_id}: recipe must match the primary app and exist")
        evidence = game.get("evidence")
        feed = ("https://tanookistudios.com/decomp-buddy/catalog.json"
                if str(game.get("catalog_id")).startswith("db:") else source["url"])
        if not isinstance(evidence, dict) or evidence.get("catalog") != feed or not evidence.get("entry"):
            raise CatalogError(f"{game_id}: source catalog entry evidence is required")
    return data


def make_index(data: dict) -> dict:
    return {
        "schema_version": 1,
        "source_catalog": data["catalog_source"]["url"],
        "games": [
            {
                "id": game["id"],
                "title": game["title"],
                "aliases": game.get("aliases", []),
                "steam_appids": [item["appid"] for item in game["steam"]],
                "status": game["status"],
                "verification": game["verification"],
                "source_type": game["source_type"],
                "source": {
                    "repository": game["source"]["repository"],
                    "tag": game["source"]["tag"],
                    "commit": game["source"]["commit"],
                    "url": game["source"]["url"],
                },
                "build": game["build"],
                "distribution": game["distribution"],
            }
            for game in sorted(data["games"], key=lambda item: item["id"])
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=CATALOG)
    parser.add_argument("--output", type=Path, help="write a deterministic Steam to runtime index")
    parser.add_argument("--check", action="store_true", help="validate the catalog without writing an index")
    args = parser.parse_args(argv)
    try:
        data = validate(json.loads(args.catalog.read_text(encoding="utf-8")))
        if args.output:
            content = json.dumps(make_index(data), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(content, encoding="utf-8", newline="\n")
        elif not args.check:
            parser.error("pass --output FILE or --check")
    except (OSError, json.JSONDecodeError, CatalogError) as exc:
        print(f"catalog: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
