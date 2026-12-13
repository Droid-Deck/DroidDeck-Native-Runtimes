# Crispy Doom for Steam AppID 2280

This recipe builds the upstream Linux source port for ARM64. It pins `fabiangreffrath/crispy-doom` commit `fdeabe4c23a833534b70aa84a22f1685aae7125d` (Crispy Doom 7.2.0) and writes `crispy-doom`, `COPYING.md`, and `UPSTREAM_COMMIT` directly into the output directory passed as the first argument.

Example invocation:

```sh
recipes/2280/build.sh /path/to/staging
```

The binary expects an original supported Doom IWAD supplied by the user, such as `DOOM.WAD` or `DOOM2.WAD`:

```sh
/path/to/staging/crispy-doom -iwad /path/to/DOOM2.WAD
```

No game data is included. Steam AppID 2280 currently identifies the combined **DOOM + DOOM II** product. Confirm the actual IWAD filenames in the installed Steam depot before enabling automatic launch; the recomp feed independently lists its Android Crispy Doom port as DOOM.

On Linux, SDL chooses the preference directory. Upstream source documents the typical path as `~/.local/share/chocolate-doom`; the compiled package name is `crispy-doom`, so SDL's normal path is `~/.local/share/crispy-doom` (or `$XDG_DATA_HOME/crispy-doom`). Savegames are stored below `savegames/<iwad-filename>/`. Steam Cloud mapping and Steam Input/overlay behavior are not tested by this cross-build.

This build disables optional SDL2_mixer and SDL2_net support. ELF dependencies observed in the ARM64 cross-build: `libSDL2-2.0.so.0`, `libm.so.6`, `libc.so.6`, and the AArch64 dynamic loader. This does not include SDL2 itself; target runtime must provide it. Source is GPL-2-or-later; upstream license is copied as `COPYING.md` from the pinned source tree. Game assets remain user-provided and are not redistributable here.

Validation performed: clean pinned-source cross-build with the WSL AArch64 GCC toolchain and existing AArch64 SDL2 sysroot; `file` and `readelf -d` confirmed AArch64 ELF and listed dynamic dependencies. No execution on an ARM Linux host or gameplay test was performed.
