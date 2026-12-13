# MDK · upstream Linux ARM64 package

This import uses the [author's pinned v2.0.0 Linux release](https://github.com/nautilusbits/mdk-sdl/releases/tag/v2.0.0).
The recipe checks the compressed file's SHA-256 and keeps only the executable.
Requires Bash, curl, coreutils and GNU tar. This is a binary import. It
does not compile code or use Android libraries.

The executable requires glibc and libm. Its help screen ran under
qemu-aarch64 with a GNU/Linux ARM64 sysroot. Gameplay is untested.
Use the original Steam data with MDKD3D.exe and TRAVERSE/TRAVSPRT.BNI.
The engine supports MDK_DATA_DIR for input and MDK_USER_DIR for private
saves and settings. No Steam adapter or redistribution approval is implied.
