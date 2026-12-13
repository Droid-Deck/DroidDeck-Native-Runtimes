# Steam native runtime catalog

`catalog.json` maps Steam app IDs to Android recompilation and source port
projects from Recompa and Decomp Buddy. [Full coverage](coverage.md) includes
the projects without a confirmed Steam mapping.
Steam IDs link to the original PC game. Each mapping has a canonical store
page as evidence. Source refs point to resolved upstream commits. No Android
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
