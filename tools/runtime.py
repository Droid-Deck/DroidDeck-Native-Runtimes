"""Validate declarative Steam recipes against inspected releases and compile a guest snapshot."""
import argparse
import json
from pathlib import Path
import re

if __package__:
    from .android import plan
    from .android_catalog import read
    from .catalog import ROOT
else:
    from android import plan
    from android_catalog import read
    from catalog import ROOT


def require(ok, message):
    if not ok:
        raise ValueError(message)


def filename(name):
    return isinstance(name, str) and re.fullmatch(r"[a-zA-Z0-9_][\w.+-]*", name)


def checksum(value):
    return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)


def compile_recipe(recipe, ports, hosts, releases):
    g = recipe
    steam = g["steam"]
    app = steam["appid"]
    ids = ports[g["id"]]
    require(g["schema_version"] == 1 and (app in ids or
            (app is None and g["status"] == "experimental")), "unmapped game")
    require(g["fallback"] == {"type": "proton"} and g["status"] in ("enabled", "experimental"), "policy")
    builds = steam["supported_builds"]
    data = g["game_data"]
    require(data["source"] == ("steam-install" if app else "local") and all(re.fullmatch(r"[\w*][\w .*+-]*", n)
            for n in data["mounts"]), "unsafe asset")
    require(all(n in data["mounts"] and checksum(h) for n, h in data["sha256"].items()), "asset hash")
    if g["status"] == "enabled":
        require(builds and all(re.fullmatch("[0-9]+", b) for b in builds) and
                filename(steam["target"]) and data["mounts"] and data["sha256"], "missing Steam pins")
    mania = app == "584400"
    require(g["saves"]["strategy"] == ("mania-cache-seed" if mania else "isolated")
            and g["integration"]["input"] == ("mania-actions" if mania else "sdl2"), "unexpected adapter")
    base = dict(name=g["name"], build=builds[0] if builds else None, builds=builds,
                target=steam["target"], assets=data["mounts"], sha256=data["sha256"])
    profiles = {}
    if "local" in g:
        local = dict(g["local"])
        require(local.pop("type") in ("linux-arm64", "local-build") and
                set(local) <= {"libraries", "engine", "direct_vulkan", "defaults"} and
                all(filename(n) for n in [local["engine"], *local["libraries"]]), "local runtime")
        profiles["local"] = dict(base, **local)
    if "runtime" in g:
        rt, source = g["runtime"], g["source"]
        host = hosts[rt["host"], rt["host_version"]]
        require(rt["architecture"] == "arm64-v8a" and
                source["type"] == "github-release" and filename(source["asset"]), "source")
        row = releases[g["id"], source["repo"], source["tag"], source["sha256"]]
        require(row["url"].endswith("/" + source["asset"]) and row["checksum_source"] == "github"
                and row["bytes"] <= 512 * 1024**2, "release")
        require(rt["type"] == ("android-archive" if "member" in row else "android-apk") and
                all(source.get(k) == row.get(k) for k in ("member", "member_sha256")), "archive member")
        if mania:
            name, names = "libGame.so", ["libGame.so"]
            require(host["id"] == "bionic-rsdk", "Mania host")
        else:
            selected = plan(row)
            require(selected and host["id"] in ("bionic-sdl2", "bionic-sdl2-cxx", "bionic-sdl2-passage"), "SDL host")
            name, names = selected
        require(rt["library"] == name and rt["entrypoint"] == ("LinkGameLogicDLL" if mania else "SDL_main")
                and rt["entrypoint"] in row["libraries"][name]["entry"], "entrypoint")
        hashes = {n: row["libraries"][n]["sha256"] for n in names}
        expected = [{"from": "lib/arm64-v8a/" + n, "to": "lib/" + n, "sha256": h}
                    for n, h in hashes.items()]
        require(g["extract"] == expected and not set(names).intersection(host["libraries"]), "extraction list")
        spec = dict(base, engine=host["engine"], libraries=names + host["libraries"], bionic=True,
                    host_sha256=host["sha256"], host_asset=host["asset"], host_id=host["id"],
                    apk_url=row["url"], apk_sha256=row["sha256"], apk_bytes=row["bytes"],
                    core=name, core_sha256=hashes.pop(name), dependencies=hashes,
                    save_adapter=g["saves"]["strategy"])
        if "release_tag" in host:
            spec["host_tag"] = host["release_tag"]
        if "member" in row:
            spec.update(member=row["member"], member_sha256=row["member_sha256"])
        if mania:
            spec["actions_engine_sha256"] = host["actions_engine_sha256"]
        profiles["android"] = spec
    require(profiles, "missing runtime")
    return dict(status=g["status"], **profiles)


def generate():
    ports = {e["id"]: e["steam"] for e in read("android-index")}
    releases = {(r["id"], r["repo"], r["release"], r["sha256"]): r
                for r in read("android-releases") if "sha256" in r}
    hosts = {}
    for host in json.loads((ROOT / "hosts/index.json").read_text()):
        key = host["id"], host["version"]
        require(key not in hosts and checksum(host["sha256"]) and
                all(filename(n) for n in [host["engine"], host["asset"], *host["libraries"]]), "host")
        if "release_tag" in host:
            require(filename(host["release_tag"]) and host.get("distribution") == "approved", "host review")
        hosts[key] = host
    games, packages = {}, {}
    directory = ROOT / "recipes"
    for path in sorted([*directory.glob("*.json"), *directory.glob("ports/*.json")]):
        game = json.loads(path.read_text(encoding="utf8"))
        profile = compile_recipe(game, ports, hosts, releases)
        if path.parent == directory:
            require(path.stem == game["steam"]["appid"], "filename does not match AppID")
            games[path.stem] = profile
        else:
            require(game["steam"]["appid"] is None and "android" in profile, "local port")
        if "android" in profile:
            key = (game["id"], game["source"]["repo"], game["source"]["sha256"])
            require(key not in packages, "duplicate package")
            packages[key] = path.stem
            if path.parent != directory:
                games[path.stem] = profile
    listings = read("android-index")
    for listing in listings:
        for port in listing["ports"]:
            key = listing["id"], port["repo"], port["sha256"]
            if key in packages:
                port["package"] = packages.pop(key)
            if port["sha256"]:
                row = releases[listing["id"], port["repo"], port["tag"], port["sha256"]]
                for field in ("url", "bytes", "member", "member_sha256", "checksum_source"):
                    if field in row:
                        port[field] = row[field]
                port["arm64"] = len(row["libraries"])
    require(not packages, "orphan recipe")
    return json.dumps(dict(schema_version=1, games=games, listings=listings),
                      indent=2, ensure_ascii=False, sort_keys=True) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "catalog/runtime.json")
    args = parser.parse_args()
    args.output.write_text(generate(), encoding="utf8", newline="\n")
