# Steam native runtime catalog

`catalog.json` is a small, reviewed mapping from Steam app IDs to Android
recompilation and source port projects listed in the DroidDeck Recomps feed.
Steam IDs link to the original PC game. Each mapping has a canonical store
page as evidence. Source refs point to resolved upstream commits. No Android
APK URLs or binaries are published in the generated runtime index.

Status means:

- `candidate`: a project appears in the Recomps feed. No compatible native
  Linux runtime recipe has been established.
- `buildable` means a checked-in recipe builds a Linux runtime from pinned
  source. The build record states whether original files are required at build time.
- `distributable`: build and redistribution rights were reviewed and approved.

The Prototype recipe runs locally because its generated game code and game
files remain user inputs. That does not grant rights to redistribute its
result. Other entries stay candidates until a separate build and license
review is complete.

Validate and emit the stable index with:

```sh
python3 tools/catalog.py --check
python3 tools/catalog.py --output catalog/index.json
python3 -m unittest tests.test_catalog -v
```

This first catalog is intentionally curated. Add an entry only after checking
its source in the Recomps feed, resolving the source tag to a commit, and
verifying the Steam app ID against that game's store page.
