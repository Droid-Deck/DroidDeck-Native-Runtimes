# Julius for Steam app 517790

Build with:

```sh
recipes/517790/build.sh OUTPUT_DIR
```

On a native Ubuntu 24.04 ARM64 runner, install `cmake`, `git`, and
`libsdl2-dev`. The recipe builds SDL2_mixer from its pinned source with
vendored MP3, FLAC and OGG Vorbis decoders, then statically links the mixer.
The resulting AArch64 `julius` executable requires `libSDL2-2.0.so.0` and
standard Linux libraries at runtime.

For an AArch64 cross build, set `CMAKE_TOOLCHAIN_FILE` to a Linux AArch64
toolchain and pass `SDL2_INCLUDE_DIR` and `SDL2_LIBRARY` for the target SDL2.
The output executable is written at `OUTPUT_DIR/julius`. The build records
the pinned source commits in `OUTPUT_DIR/provenance.json` and copies the
Julius and SDL2_mixer license texts into `OUTPUT_DIR/licenses/`.

Julius accepts `julius [OPTIONS] DATA_DIR`. Pass the installed Caesar III
directory as the final argument. Julius expects the original 1.0.1.0 game
files there. Initialization checks for `c3.eng` or `c3_mm.eng`, and later
loads game assets such as `c3_model.txt`, map language files and
`mission1.pak`. The game files are not included in this recipe or output.

Saves are written relative to the selected Caesar III data directory. They
include `autosave.sav`, manual save files, and campaign autosaves such as
`Citizen.sav` through `Caesar2.sav`. This currently puts saves alongside the
Steam game files, so a launcher integration should redirect save writes to a
per-user state directory before advertising Proton save compatibility.

Julius is licensed under AGPL-3.0-or-later as stated in its
`LICENSE.txt`. The recipe copies that license. Any distributed modified
binary still needs its complete corresponding source and other AGPL notices.
