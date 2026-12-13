# Steam runtime recipes

The [guest snapshot](../catalog/runtime.json) combines 427 Android listings
and 478 port records with individually reviewed runtime profiles. Each
listing retains all forks, Steam matches, observed ABI count, route and
device notes. The 476 pinned archives support inspection. HTTP 404 entries
stay visible. Only ports with a package key have an Android extraction plan.

## Recipe files

* [Sonic Mania](../recipes/584400.json) has an Android RSDK host and a
  local Linux option. The game library comes from the upstream APK.
* [Prototype](../recipes/10150.json) requires a local build. Its Android
  forks remain inspection entries.
* [Raptor](../recipes/358360.json) shows the shared SDL2 adapter. Its empty
  Steam build list and experimental status block automatic launch.
* [OpenJazz](../recipes/ports/openjazz.json) shows a nested APK. The ZIP,
  inner APK and every selected library have independent SHA-256 pins.

For a game using an existing host, add one recipes/APPID.json for a mapped game or
recipes/ports/KEY.json for a local probe. Start from a similar recipe. Use
the exact listing ID, release, ARM64 entry library and dependency closure in
[the archive review](../catalog/android-releases.json). Paths map only from
lib/arm64-v8a to lib. Keep experimental status until the Steam executable,
build, asset patterns, hashes and state layout have been tested. Game data
uses private directories with links to Steam files. Linked files remain
writable by the game. Host-specific paths or Java interactions can require
new adapter code. The compiler rejects unknown hosts, unexpected library
substitutions, missing pins and activation without Steam data checks.

## Build and publish metadata

Run from the checkout root on Linux. Use Python 3.11+, Android NDK
30.0.16248370 for shared SDL2 hosts, curl, tar and zstd.

```sh
python3 tools/build_host.py --out dist
python3 tools/runtime.py
python3 -m unittest discover -s tests
sha256sum catalog/runtime.json
```

Compare the build output with [the host pins](index.json). The base host
accepts DD_GAME_LIBRARY for SDL_main. The C++ variant adds the NDK runtime.
The Passage variant also reads a private local asset folder. Build the
[RSDK host](../recipes/584400/bionic) separately. Never publish the private
asset folder, extracted game libraries or upstream APKs with a host.

CI publishes metadata. The current hosts are local only. A future approved
host may specify distribution=approved and release_tag in hosts/index.json
after review. The guest fetches only from the runtime repository release
and checks the archive digest. To ship the current snapshot, copy it into
DroidDeck as tools/linuxfs/overlay/usr/local/bin/droiddeck-native.json.
For a trusted metadata update without rebuilding the app, use the guest's
--import-catalog with an independently verified digest. An override persists
until --bundled. Existing installed engines stay selected. No catalogue
update silently overwrites an installed engine or a Windows installation.

## Pocket FIT Elite check, 2026-12-13

The guest installer staged all 24 Android packages offline in a Linux
fixture. Six shared-host packages also ran directly in a temporary private
no-proot session on a Pocket FIT Elite with X11 and dummy audio. The
installed DroidDeck APK was left in place. No Steam AppID was activated.

| Package | APK source | Direct observation |
|---|---|---|
| passage-android | Verified cache | Rendered gameplay after synthetic Space and Right |
| 358360 | Verified cache | Raptor setup menu |
| 1703070 | Device download | Small Airborne Ranger list with unclear text |
| 2229840 | Verified cache | Red Alert requested imported data |
| openjazz | Verified nested APK | Exit 255 without a window |
| 566050 | Device download | Zeus exited 1 without a window |

The device also listed all 478 ports and inspected the cached Airborne
Ranger APK. These checks do not establish Steam Input, overlay, Cloud or
Stop support. The Thor results in the Android index used the earlier hosts.
