# Sonic Mania on Android ARM64

This is a local alternative for Steam AppID 584400, build 3617885.
The game logic comes from the unmodified arm64-v8a libGame.so in the
[v0.8.6 APK](https://github.com/awkto/sonicmania-mobile/releases/tag/v0.8.6).
The Android frontend depends on an Activity. We build a separate Android
NDK executable from that release's RSDK source, with the desktop SDL2 X11
backend, software rendering and miniaudio AAudio. We omit the mobile map
and touch UI. The host resolves LinkGameLogicDLL at runtime and logs its
library path. It never compiles the game's Windows executable.

Use Linux x86-64 with Bash, Git, curl, CMake, Ninja, dpkg-deb, tar, zstd,
unzip, Python 3.11+ and Android NDK 27.2.12479018. Supply a DroidDeck
checkout with the matching Bionic input and tag helpers (tested at
5b8630835). Run from the runtime repository root.

```sh
export ANDROID_NDK_HOME="$HOME/android-sdk/ndk/27.2.12479018"
bash recipes/584400/bionic/build.sh /path/to/DroidDeck dist
```

The script pins the APK, its game library, the host source commit,
the Bionic image libraries, SDL headers and both helper sources.
It packages only the host and 18 ARM64 libraries. Keep the output local.
Distribution has not been reviewed. The game data comes from your Steam
installation. The archive does not contain Data.rsdk.

Transfer the archive to the no-proot guest with the experimental
[DroidDeck Native tool](https://github.com/Droid-Deck/DroidDeck/pull/4182).
Use the checksum printed by your build.

```sh
droiddeck-native --apk-core --direct-pad 584400 /path/to/584400-android-arm64.tar.gz --sha256 CHECKSUM
```

Select DroidDeck Native in Steam's Compatibility settings. Steam launches
the host via Android's linker and tracks it as the game. The guest maps
the Steam library path into Android and keeps saves in the account's
`android/` subdirectory under `~/.local/share/droiddeck-native/584400/`.
Returning to Proton leaves this state intact.

The optional direct pad reads controller one through DroidDeck's input
bridge. This bypasses Steam Input remapping for gameplay. Omit the flag to
test Steam's virtual pad. See [hardware results](../../../catalog/validation.md).
