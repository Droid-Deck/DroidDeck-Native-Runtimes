# Android ARM64 library review

These are repeatable static checks of release APKs associated with catalog
games. The APK digest is verified before extraction. The inspector reports
ELF architecture, shared-library dependencies and exported JNI entry points.
It does not load code. A "Bionic standalone candidate" only means its dynamic
interface has no obvious Android frontend dependency. It does not establish
game compatibility, licensing, or safe redistribution.

Seven pinned releases and whole-file hashes are in [android-apk-probes.json](android-apk-probes.json).
Run `python3 tools/inspect_apk.py APK --sha256 HASH` with Android-capable
readelf available on PATH.

## Results

| Game and release | Library | Static evidence | Practical path |
|---|---|---|---|
| Sonic Mania v0.8.6 | libGame.so | AArch64. Needs only libc.so, libdl.so and libm.so. No JNI exports. | Reusable game-logic library. This was loaded by the separate Android host and reached gameplay under Steam on AYN Thor. |
| Sonic Mania v0.8.6 | libRetroEngine.so | AArch64. JNI exports for Android GameActivity, SDL, Paddleboat and game UI. Needs EGL, GLES3, OpenSLES, Android and JNI graphics APIs. | The APK frontend is Activity-coupled. Rebuild the matching RSDK source against guest X11/AAudio, then dynamically load libGame.so, as in the [Bionic recipe](../recipes/584400/bionic). |
| Prototype protodroid-v0.15 | libmain.so, libmain_v80.so | AArch64 JNI entrypoints. Need Android, logging, SDL and audio. Depend on APK's libFAudio, libSDL2 and libdxvk_d3d9. | No separate game-logic library was found. A host needs to recreate the Android entry/Activity surface or port the available source to Linux. |
| Prototype protodroid-v0.15 | libSDL2.so | AArch64 with JNI lifecycle and HID methods, Android, GLES and OpenSLES. | This bundled frontend cannot serve as a plain Linux SDL replacement. Build desktop SDL or supply its Android framework shim. |
| Prototype protodroid-v0.15 | libdxvk_d3d9.so | AArch64; only standard Bionic libraries appear in ELF NEEDED. | Potentially reusable component, but an ELF import scan does not establish loader compatibility or functionality. It is an Android-side graphics dependency, not evidence that libmain.so can run headlessly. |
| Caesar III / Julius v1.8.0 | libjulius.so | AArch64. Exports SDL_main and Java_com_github_bvschaik_julius_JuliusMainActivity_gotDirectory. Imports SDL_AndroidGetActivity, SDL_AndroidGetJNIEnv and SDL_AndroidShowToast. | Test the SDL host with a directory adapter and the matching mixer library. The Activity calls need separate handling. |
| MDK v2.0.0 | libmain.so | AArch64. Exports SDL_main, JNI_OnLoad, Java_io_github_nemo22_mdk_game_MdkData_copyFolder and Java_io_github_nemo22_mdk_game_StorageChoice_folder. Direct GLES, OpenSLES and Android dependencies. | No separate game core. SDL entry exists, but Android storage/Activity JNI and renderer are linked into the main library. Port from source or satisfy that Java bridge. |
| Raptor v0.8.2 | libraptor.so | AArch64. Exports SDL_main. Its bundled SDL2 needs Android, GLES and OpenSLES. | The [Android SDL host](../recipes/358360/bionic) loaded the unchanged library with X11 SDL2 and a storage adapter. The setup menu rendered on Thor. Retail gameplay remains untested. |
| Wolfenstein 3D / ECWolf 1.4.2 | libecwolf.so | AArch64. Exports SDL_main, JNI_OnLoad, and input JNI such as Java_com_beloko_idtech_wolf3d_NativeLib_doAction. Depends on Android SDL/touch controls, EGL/GLES and OpenSLES. | No cleanly separated core in this APK. The SDL entry makes the upstream Linux build the lower-cost route; Android touch/UI hooks need removal or a shim. |
| OpenTTD 1.9.1.77 | libapplication.so and libsdl_main.so | AArch64. libapplication.so exports SDL_main. libsdl_main.so exports JNI_OnLoad and Activity startup callbacks. The SDL 1.2 layer depends on GLES and Android JNI helpers. | The Activity supplies settings, storage, graphics and input callbacks. The SDL2 host needs a different backend for this release. |

## Assessment

Sonic Mania demonstrates the most reusable shape for this project. APKs can
contain a clean recomp logic library behind a coupled Android UI. Build a
small Bionic host, replace the frontend and load the game logic library.

Prototype exposes a harder shape. Its APK couples game logic and renderer
inside libmain.so, which has JNI exports and Android dependencies. Its
standalone libdxvk_d3d9.so is interesting for later experiments, but does
not separate the game's JNI startup or renderer. Existing Linux ARM64 source
compilation remains the practical route until an Android-host shim or source
port is implemented.

Five additional catalog APKs confirm that SDL's SDL_main export is common
and useful as a porting seam, while the bundled Android SDL libraries retain
JNI and Android graphics/audio dependencies. Julius, MDK, Raptor, ECWolf and
OpenTTD expose no equivalent to Sonic Mania's clean LinkGameLogicDLL
boundary in the inspected APKs. Their SDL_main symbols are evidence of an
SDL launch path, not proof that they can be called without their Android
startup glue. Existing Linux source builds are strong starting points for
those titles.

The next catalog pass should pin one release APK for each recomp project,
identify whether its game logic is a distinct ELF, then classify Android UI,
graphics, audio and input dependencies independently. Static "candidate"
results need a real host launch before upgrading them to supported recipes.
