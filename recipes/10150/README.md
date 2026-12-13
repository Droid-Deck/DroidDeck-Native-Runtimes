# Prototype (Steam AppID 10150)

This recipe builds the Linux ARM64 ProtoDroid host, native DXVK D3D9 backend,
FAudio and stb libraries for DroidDeck Native. It pins ProtoDroid to
`18ba66bd0945e405aaded0de5ff8848a8cd07932` and DXVK 2.5.3 to
`c707d9026f33b6ab89639f154b6ac5f6326fa037`. It applies ProtoDroid's
unified-memory DXVK patch and adds the SDL window readiness function required
by the Linux host.

## What gets compiled

The Steam DLL is a version check. The recipe compiles the 193 generated C
translation units already in the pinned upstream tree into `proto-native`.
It does not translate the player's EXE or DLL on first launch. The result
can be installed once and reused. The current build targets an x86-64
Linux build host with a cross compiler, separate from the handheld.

The [v0.15 Android release](https://github.com/Nazatric/ProtoDroid/releases/tag/protodroid-v0.15)
contains 14 ARM64 libraries. Both `libmain.so` and `libmain_v80.so` use
Android's libc, libandroid, liblog and JNI. The included SDL2 also uses
OpenSL ES. None is a drop-in Linux engine. To repeat the check on Linux
with binutils from the repository root:

```sh
gh release download protodroid-v0.15 -R Nazatric/ProtoDroid -p prototype.apk -D /tmp
python3 tools/inspect_apk.py /tmp/prototype.apk --sha256 ff0f3ec6b5f979ac5cc4ba47a8bd61150ca2b1aa300243b9d14a7257a197c8c2
```

## Build locally

Use Ubuntu 24.04 or later with the ARM64 GNU cross compiler, binutils,
Android NDK 27.2.12479018, Meson, Ninja, make, pkg-config, glslang-tools,
Git, curl, xz, Python 3.11+ and dpkg-deb installed. Set `ANDROID_NDK_ROOT`
to your Linux x86-64 NDK directory. The script
fetches pinned Ubuntu Resolute ARM64 development packages and verifies each
download against the SHA-256 in Ubuntu's package index.

Install Prototype build 19788432 in Steam and point the recipe at that
installation. The build checks the exact SHA-256 of
`prototypeenginef.dll` before compiling. Run:

```sh
recipes/10150/build.sh "/path/to/steamapps/common/Prototype" /tmp/prototype-runtime
```

The output contains `proto-native`, the three shared libraries expected by
the profile, and build metadata. The temporary source and dependency trees
are removed at exit. Only the chosen output directory persists.

## Source and redistribution

The ProtoDroid tree contains statically recompiled game code and a copy of
game-specific data. The engine sources and output are for the owner's local
build and use. Do not publish the source checkout, object files, generated
engine binary, game DLL, or assembled runtime package. A public service must
not build or distribute game-derived outputs without rights to do so. The
recipe intentionally asks for an existing local Steam install and checks its
DLL; it does not fetch the game from Steam or package any game files.

The exact project licensing and distribution terms must be reviewed before
publishing any runtime artifact. DXVK uses the zlib/libpng license. This
repository stores build instructions only.
