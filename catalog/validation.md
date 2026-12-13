# ARM64 device results

AYN Thor running Android, DroidDeck Linux ARM64 guest, December 12–13, 2026.
The Steam tests used staged guest scripts from [draft PR 4182](https://github.com/Droid-Deck/DroidDeck/pull/4182).
The installed Android app was unchanged. The other six checks launched the
executables in the guest without retail game data. They establish startup
only. Neither the catalog nor the tests enable public downloads.

| Steam product | Observed | Still open |
|---|---|---|
| Prototype 10150 | Steam build 19788432. First mission, both sticks, tutorial buttons, local reload, Big Picture and Steam stop. | Steam Cloud, signed Android snapshot guard, distribution review |
| Sonic Mania 584400 (Linux) | Steam build 3617885. Steam tracked the AArch64 game process and focused the game window. Loaded Data.rsdk and reached Green Hill Zone 1. D-pad moved the character. Keyboard A confirmed and Enter paused. Steam Stop ended the process. | First launch exited early, retry worked. Controller confirmation, jump and pause need verification. No overlay, save reload or Cloud proof. |
| Sonic Mania 584400 ([Android](../recipes/584400/bionic)) | Same Steam build. Steam fetched and verified the APK with a pre-staged host. Android linker64 loaded libGame.so. AAudio initialized. The official Steam Input action set drove menu selection, movement and pause without direct pad. Guide opened Big Picture. Steam Stop removed both processes with exit code 0. Local save reload worked. A separate empty-profile test imported Steam's synced cache once and left the source unchanged. | Custom remaps, two-way Cloud, injected overlay, audio quality and long sessions unverified. |
| Raptor 358360 ([Android](../recipes/358360/bionic)) | Unchanged APK libraptor.so reached the setup menu on the game X11 display twice, including a clean recipe rebuild. | No retail files, Steam launch or gameplay proof. |
| DOOM + DOOM II 2280 | Crispy Doom reported 7.2.0. | Identify classic IWAD paths. Mixer and network disabled. |
| Caesar III 517790 | Julius printed usage for an unsupported version flag. | Private writable data directory, retail launch |
| MDK 38450 | Printed SDL3 engine help. | Verify MDK_DATA_DIR and private MDK_USER_DIR with retail install |
| Little Big Adventure 2 398000 | lba2cc printed help. | Locate lba2.hqr under Common or CommonClassic |
| Quake 2310 | Engine requested original id1/pak0.pak. | Point QUAKE_BASEDIR at the original data parent, check save path |
| Raptor 358360 | Gamescope created a swapchain. | Verify GLB version and data layout, audio and input |

The Android catalog inventory records GitHub release names and top-level
source tree markers. For matching archives, SHA-256 was compared with the
release metadata before checking little-endian 64-bit ELF headers for
EM_AARCH64. An AppImage header covers its launcher only. These checks cannot
establish game logic, data compatibility, licensing or playable performance.
No APK libraries were assumed to work in the guest.
