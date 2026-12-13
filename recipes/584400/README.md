# Sonic Mania ARM64 build

This recipe cross-compiles the Sonic Mania decompilation and its pinned RSDKv5U
submodule into one AArch64 Linux executable. The game logic is compiled into
`sonic-mania-native`; this is more than the generic RSDK interpreter. It does
not include the original game assets.

## Build

Use WSL/Linux with CMake, Git, Python 3, `dpkg-deb`, an AArch64 Linux GCC/G++
cross toolchain, and an ARM64 sysroot containing SDL2 development headers and
`libSDL2.so`. Set `AARCH64_SYSROOT` to that sysroot, then run:

```sh
python3 tools/build.py 584400
```

The build downloads six pinned Ubuntu ARM64 Ogg/Theora development packages,
checks their package-index SHA-256 values, and extracts them into a temporary
directory. It does not install packages system-wide. The source clone is fixed
at Sonic Mania Decompilation commit
`a6daef9262660291bcb52571c52eb57bf19ee60c`; its recursive RSDKv5 submodule is
checked against the catalog pin
`bd5939658fa9987bd2d4384799cacd57aa432eec`. Temporary sources and dependency
files are deleted after the build. Only the requested output directory is
retained.

## Game files and launch

The executable requires `Data.rsdk` from the user's own supported PC copy of
Sonic Mania at runtime. The upstream project requires official release assets;
the recipe neither downloads nor copies them. The [DroidDeck draft](https://github.com/Droid-Deck/DroidDeck/pull/4182)
checks build 3617885 and the data hash, then launches in a private per-account
directory. The Thor reached Green Hill Zone 1 through Steam. D-pad movement
worked. Use keyboard A for confirmation and Enter for pause if controller
buttons do not respond. See [device results](../../catalog/validation.md).

## Licensing and distribution limits

Both upstream license files are copied beside the output. The Sonic Mania and
RSDK decompilation licenses explicitly prohibit commercial use, require clear
attribution, and restrict redistribution of assets. The RSDK license also
requires DLC disabled in any pre-built executable offered to anyone; this
recipe sets `RETRO_DISABLE_PLUS=ON`. Do not publish binaries or use this in a
commercial service without a rights review. No game assets or built binaries
are checked into this repository.
