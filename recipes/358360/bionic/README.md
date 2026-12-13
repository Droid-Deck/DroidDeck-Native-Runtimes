# Raptor Android SDL host

Experimental menu test for AppID 358360. The Android v0.8.2 release
exports SDL_main. Its only imported Android-specific SDL function is
SDL_AndroidGetExternalStoragePath. The host supplies a writable path
and loads the unchanged libraptor.so with an Android build of SDL2
that supports X11. It does not load the APK's Activity or SDL library.

On x86-64 Linux use Android NDK 27.2.12479018, Bash, Python 3.11+,
curl, unzip, tar and zstd. Run from the repository root.

```sh
export ANDROID_NDK_HOME="$HOME/android-sdk/ndk/27.2.12479018"
bash recipes/358360/bionic/build.sh dist
```

Keep the resulting archive local. Transfer it and run.sh to a private
folder under /root or /tmp in a no-proot DroidDeck guest. From there run

```sh
tar xzf 358360-android-arm64.tar.gz
sh run.sh
```

The launcher uses the session's game display :1 and the guest's X11
socket directory. It puts settings and data under ./state. The packaged
test on AYN Thor rendered the 1280 × 720 Run Raptor / Run Setup / Exit
menu in X11. This was a direct guest test, without the retail GLB files.
Steam launch, compositor focus, audio, controls, saves and gameplay remain
untested. No automatic Steam profile is enabled for this game.
