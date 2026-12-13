# DroidDeck Native runtimes

ARM64 runtime recipes for [DroidDeck](https://github.com/Droid-Deck/DroidDeck)'s
experimental Steam compatibility tool. The [catalog](catalog/catalog.json) maps
original Steam games to pinned upstream projects from the Recomps tab. A
catalog match alone does not imply compatibility. The [index](catalog/index.json)
lists build and distribution status separately.

## Steam recipes

[Runtime catalogue](catalog/runtime.json) contains every Android listing and
port, including unverified and unavailable releases. The guest can list and
inspect them without activating a game. [Recipe format and deployment](hosts/README.md)
cover how a reviewed game graduates from local testing to Steam.

## Full Android catalog review

[Browse Android results](catalog/android.md) · [Download the offline filter](https://raw.githubusercontent.com/Droid-Deck/DroidDeck-Native-Runtimes/main/catalog/android.html) · [Linux inventory](catalog/coverage.md)

The Android review covers 427 listings and 478 port references. Of 476
downloaded archives, 442 contained ARM64 libraries across 399 listings.
The SDL2 host builds 23 local packages covering 22 listings. Eight have
Steam matches. These packages are development probes and stay out of
Steam's automatic launch path. See [Android evidence](catalog/README.md).

The usual Steam path runs Linux ARM64 executables in DroidDeck's guest.
The [Android ARM64 pilot](recipes/584400/bionic) runs Sonic Mania's APK
game library through Android's system linker under Steam. It needs a
matching Android host and a separate local build. The [APK library review](catalog/android-apk-review.md)
compares seven pinned Android releases. The [Raptor Android recipe](recipes/358360/bionic)
reached its setup menu on the Thor. It still needs a retail gameplay test.

The curated index covers 218 Steam IDs. The Android report links 237 listings
to those games, including 20 alternate ports. Five source builds and three checksum-pinned
upstream imports are available locally. See [device results](catalog/validation.md)
before selecting a game. None of the packages is published here.

## Try an Android library locally

On Linux with Python 3.11+, curl, tar, zstd and ANDROID_NDK_HOME set to
NDK 27.2.12479018 (30.0.16248370 for Zeus), list or build an inspected port.
This downloads pinned upstream files and compiles a small ARM64 host.

```sh
python3 tools/android.py
python3 tools/android.py raptor
python3 tools/android.py passage-android --data-dir dist/passage
tar xzf dist/passage-android-078deb0b6e39.tar.gz -C dist/passage
cp recipes/358360/bionic/run.sh dist/passage/
```

For Passage copy the resulting folder to a private location such as
`/tmp/passage` in a no-proot DroidDeck guest. Run
`cd /tmp/passage && SDL_AUDIODRIVER=dummy sh run.sh` in that session.
This diagnostic mode is silent. Space starts play. The local assets folder
must sit alongside sdl-host. Keep it private and reuse it on subsequent
builds by omitting --data-dir. Other ports need their own data layouts.
Only run upstream code you trust. A checksum verifies the file's identity.

## Build Prototype locally

Use the [recipe prerequisites](recipes/10150/README.md) and your own Steam
installation of build 19788432. Run these commands from the repository root.

```sh
python3 tools/catalog.py --check
python3 tools/build.py 10150 --game-dir "/path/to/steamapps/common/Prototype"
```

The build prints the SHA-256 and filename of an archive in `dist/`. Transfer
that archive to your own DroidDeck Linux guest. With the native tool installed,
replace the two placeholders below with the archive path and the checksum
printed by your build.

```sh
droiddeck-native 10150 /path/to/runtime.tar.gz --sha256 CHECKSUM
```

In Steam select Prototype → Properties → Compatibility → DroidDeck Native.
Steam keeps its original install. Return to Proton by changing the same
selection. The pilot has separate local saves. Do not rely on cloud sync
or session snapshots for the local engine.

## Build Julius locally

On ARM64 Ubuntu with CMake, Git and libsdl2-dev, run
`python3 tools/build.py 517790`. See the [Julius recipe](recipes/517790/)
for cross compilation. CI builds the executable without proprietary data
and discards it. Playing requires the original Caesar III files. Steam
launch support is pending because Julius writes saves into its data directory.

## Distribution

Prototype involves statically translated game code. Keep the resulting
archive local. No game files, generated translations, or runtime binaries
are checked in here. The catalog workflow uploads only metadata. A future
public runtime must have a data-free build, an approved distribution review
including upstream license obligations, and a matching release pin in the
app. The app verifies the pinned archive digest before installing anything.

## Development

For upstream APKs, use `python3 tools/inspect_apk.py FILE --sha256 DIGEST`
on Linux to check the pinned ARM64 shared libraries for Android dependencies.
The tool uses binutils and never runs the libraries. A manual review result
still requires checking the ABI, transitive dependencies, host entry point,
distribution terms and actual gameplay. See [Prototype](recipes/10150/README.md)
for an example that needs a Linux source build.

1. Check the original game ID, upstream tag and resolved source commit.
   Document the evidence in the [catalog](catalog/README.md).
2. Add an isolated recipe under `recipes/APPID/build.sh`. Declare only
   necessary Linux ARM64 executables and shared libraries. Build output
   must go into the directory passed as the final argument.
3. Regenerate the index and run the checks.

```sh
python3 tools/catalog.py --output catalog/index.json
python3 tools/inventory.py
python3 tools/android_catalog.py
python3 -m unittest discover -s tests -v
```

The packager emits a deterministic archive for identical input files. It
rejects links, missing files and unexpected ELF architectures. Changes to
source pins or build flags can still change the executable bytes.
