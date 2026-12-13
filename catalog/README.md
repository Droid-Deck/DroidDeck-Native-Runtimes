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
