# Steam native runtime catalog

`catalog.json` maps Steam app IDs to Android recompilation and source port
projects from Recompa and Decomp Buddy. [Full coverage](coverage.md) includes
the projects without a confirmed Steam mapping.
Steam IDs link to the original PC game. Candidate IDs can use title and
type from Steam app metadata via SteamCMD. Promotion requires a checked
store page. Edition, depot and data compatibility need separate checks.
An app's related_listings links alternate ports in the Android and coverage
reports only. It never grants them the primary project's launch recipe.
Source refs point to resolved upstream commits. No Android
APK URLs or binaries are published in the generated runtime index.

Status means:

- `candidate`: a project appears in the Recomps feed. No compatible native
  Linux runtime recipe has been established.
- `buildable` means a checked-in recipe builds a Linux runtime from pinned
  source. The build record states whether original files are required at build time.
- `importable` means the recipe downloads an upstream Linux ARM64 archive,
  checks its pinned SHA-256 and extracts an explicitly named executable.
- `distributable` requires an approved distribution review.

The Prototype recipe checks an installed game DLL and compiles generated
C already present upstream. Its output stays local. All build and import
statuses describe packaging only. [Validation](validation.md) records launch
and gameplay separately.

Validate and emit the stable index with:

```sh
python3 tools/catalog.py --check
python3 tools/catalog.py --output catalog/index.json
python3 tools/inventory.py
python3 tools/android_catalog.py
python3 -m unittest tests.test_catalog -v
```

This first catalog is intentionally curated. Add an entry only after checking
its source in the Recomps feed, resolving the source tag to a commit, and
verifying the Steam app ID against that game's store page.

## Refresh the Android inventory

Use a fresh directory for each feed snapshot. The exporter runs as an
isolated Robolectric test in DroidDeck. Copy `tools/ExportPortsTest.kt`
to `app/src/test/java/com/droiddeck/launcher/ports/` in a disposable
DroidDeck checkout. Save Recompa index.json, Decomp Buddy catalog.json
and Decomp Buddy plans.json under `/tmp/dd-ports/` as `recompa-full.json`,
`buddy-full.json` and `plans-full.json`. Run
`./gradlew :app:testReleaseUnitTest --tests '*ExportPortsTest'`.
This uses the app's PC-origin filtering, Android ABI selection and merge rules.

From this repository, run `python3 tools/scan_releases.py /tmp/dd-ports`
with an authenticated GitHub CLI. The scan caches repository trees and
release metadata. It does not download binaries. For each manually checked
archive, record its verified `sha256:HEX` key and array of ARM64 ELF member
names in `checks.json`, or leave the object empty for metadata-only results.
Run `python3 tools/inventory.py /tmp/dd-ports` and review the coverage diff,
including changed tags, removed listings and the expected total in the tests.
This process never promotes a game to a Steam runtime automatically.

## Android evidence

[Android index](android-index.json) groups all ports by listing. Save
[the HTML file](android.html) locally and open it offline to filter by
game, Steam ID, route, repository or Thor observation. The
[release snapshot](android-releases.json) contains metadata only.
Of the 476 inspected releases, 447 matched GitHub digests and 29 have
local SHA-256 pins only. Far Cry 2 and PokéDefense returned HTTP 404.
Replacement downloads are marked with `replaced_asset`. An ARM64 library
can be middleware, a launcher or a helper. Route labels identify a next
engineering check. Only the 23 local SDL2 plans are handled by tools/android.py.

To refresh a port, inspect its release locally using GNU readelf and the
NDK llvm-nm on PATH. For SDL2 use the X11 library under usr/lib from the
image pinned in tools/android.py.

```sh
python3 tools/scan_android.py release.apk --sdl /path/to/usr/lib/libSDL2.so
python3 tools/android_catalog.py
python3 -m unittest discover -s tests
```

Before regenerating, replace that port's scan fields in android-releases.json,
match the outer hash to GitHub's release digest if available and review any
nested APK selection. Set checksum_source to local if there is no published
digest. The host replaces APK SDL2, checks imported SDL symbols and includes
the game's transitive library dependencies. Dynamic loading, Java callbacks,
audio, graphics and paths still need device tests. Never carry observations
over to a new hash.

### Thor session, 2026-12-13

[Results](android-tests.json) are keyed by upstream SHA-256. For each
SDL2 plan, start run.sh in a fresh private guest directory on display :1,
check for new X11 windows after 2.4 seconds, then stop and inspect logs
and state. No retail game files were supplied. Retests used dummy audio
for Tristan, Crispy Doom, fheroes2, OpenBGI, OpenJazz, OpenJKDF2, Passage,
System Shock and Zeus. The last three needed the NDK C++ runtime preloaded.
Passage reached the title and rendered gameplay after Space and Right
via X11 with its APK assets. No joystick was detected. Airborne Ranger
rendered a list with unclear text. Raptor displayed Run, Setup and Exit.
No direct probe here establishes Steam Input, overlay, Stop or Cloud.
See [validation](validation.md) for the separate Steam Sonic Mania test.
