# DroidDeck Recomps coverage

Android feed snapshot · 2026-12-13 · 348 Recompa + 216 Decomp Buddy before merging.
**427 entries** across 477 repositories. A game can have multiple ports. Each row represents one entry in the app.

- 41 have a release filename suggesting Linux ARM64.
- 145 more have a top-level build file or Linux directory.
- 240 have neither signal in the checked release and repository root.
- Incomplete with no positive signal and at least one unavailable lookup: 1.

These are discovery signals. A build file can target Android only. An ARM64 ELF can be a launcher or require extra data. Missing signals leave nested builds and other versions open. See [raw observations](inventory.json) for tags, tree IDs, filenames and checksums. Steam mappings are reviewed separately. See [device results](validation.md) for gameplay and input limits.

| Android listing | Steam mapping | Linux ARM64 evidence |
|---|---|---|
| [Blood: One Unit Whole Blood](https://github.com/AdrianPol-projects/NotBlood-Chosen) | [299030](https://store.steampowered.com/app/299030/Blood_One_Unit_Whole_Blood/) | ARM64 ELF observed |
| [Carmageddon 2](https://github.com/Link4Electronics/Carpocalypse2) | [282030](https://store.steampowered.com/app/282030/Carmageddon_2_Carpocalypse_Now/) | AppImage launcher only |
| [Corridor 7: Alien Invasion](https://github.com/jeddhor/EC7Wolf) | [1341890](https://store.steampowered.com/app/1341890/Corridor_7_Alien_Invasion/) | ARM64 ELF observed |
| [Ignition](https://github.com/xesf/ignition) | [577990](https://store.steampowered.com/app/577990/Ignition/) | AppImage launcher only |
| [Jagged Alliance 2](https://github.com/ja2-stracciatella/ja2-stracciatella) | [1620](https://store.steampowered.com/app/1620/Jagged_Alliance_2_Gold/) | AppImage launcher only |
| [Little Big Adventure 2](https://github.com/LBALab/lba2-classic-community) | [398000](https://store.steampowered.com/app/398000/Little_Big_Adventure_2/) | [importable](../recipes/398000/build.sh) · guest usage |
| [MDK](https://github.com/nautilusbits/mdk-sdl) | [38450](https://store.steampowered.com/app/38450/MDK/) | [importable](../recipes/38450/build.sh) · guest usage |
| [OMSI 2](https://github.com/openOMSI-org/openOMSI) | [252530](https://store.steampowered.com/app/252530/OMSI_2_Steam_Edition/) | ARM64 ELF observed |
| [Plants vs. Zombies](https://github.com/wszqkzqk/PvZ-Portable) | [3590](https://store.steampowered.com/app/3590/) | ARM64 ELF observed |
| [Quake](https://github.com/marcinkoza0922/quake-source-port) | [2310](https://store.steampowered.com/app/2310/Quake/) | [importable](../recipes/2310/build.sh) · guest data prompt |
| [SeaDogs: To Each His Own](https://github.com/maxyo/seawolves) | [223330](https://store.steampowered.com/app/223330/Sea_Dogs_To_Each_His_Own/) | ARM64 ELF observed |
| [Titanic: Adventure Out of Time](https://github.com/itskenny0/titanic-godot) | [785480](https://store.steampowered.com/app/785480/Titanic_Adventure_Out_Of_Time/) | ARM64 ELF observed |
| [Wolfenstein 3D (ECWolf)](https://github.com/ECWolfEngine/ECWolf) | [2270](https://store.steampowered.com/app/2270/Wolfenstein_3D/) | ARM64 ELF observed |
| [A Hat in Time](https://github.com/zwaetschge/hatintime-android) | [253230](https://store.steampowered.com/app/253230/) | No signal |
| [A short hike](https://github.com/Juanmote/a-short-hike-android) | [1055540](https://store.steampowered.com/app/1055540/) | No signal |
| [Against the Storm](https://github.com/udarmolota/StormDroid) | [1336490](https://store.steampowered.com/app/1336490/) | No signal |
| [Age of Empires II: HD Edition](https://github.com/Dreamaker12313/OpenAok-HD) | [221380](https://store.steampowered.com/app/221380/) | Build hint |
| [Airborne Ranger](https://github.com/xor2003/airborn-ranger) | [1703070](https://store.steampowered.com/app/1703070/) | No signal |
| [Akane](https://github.com/Juanmote/akane-android) | [884260](https://store.steampowered.com/app/884260/) | No signal |
| [Army Men RTS Evolved](https://github.com/codepdbh/army-men-rts-android-evolved) | [694500](https://store.steampowered.com/app/694500/) | No signal |
| [Assassin's Creed II](https://github.com/zwaetschge/assassins-creed-2-android) | [33230](https://store.steampowered.com/app/33230/) | No signal |
| [Assassin's Creed: Brotherhood](https://github.com/zwaetschge/assassins-creed-brotherhood-android) | [48190](https://store.steampowered.com/app/48190/) | No signal |
| [Assassin's Creed: Director's Cut](https://github.com/zwaetschge/assassins-creed-android) | [15100](https://store.steampowered.com/app/15100/) | No signal |
| [Assassin's Creed: Revelations](https://github.com/zwaetschge/assassins-creed-revelations-android) | [201870](https://store.steampowered.com/app/201870/) | No signal |
| [Balatro](https://github.com/rosbean/balatro-dualscreen) | [2379780](https://store.steampowered.com/app/2379780/) | No signal |
| [Baldur's Gate 3](https://github.com/zwaetschge/baldurs-gate-3-android) | [1086940](https://store.steampowered.com/app/1086940/) | No signal |
| [Banished](https://github.com/fran-cap/OpenBA) | [242920](https://store.steampowered.com/app/242920/) | Build hint |
| [Barony](https://github.com/DifferentNet/barony-android-port) | [371970](https://store.steampowered.com/app/371970/) | Build hint |
| [Batman: Arkham City GOTY](https://github.com/Plastiquewind/BatmanArkhamCityRecomp) | [200260](https://store.steampowered.com/app/200260/) | No signal |
| [Bioshock](https://github.com/phys-winner/pc_decomp_bs1) | [7670](https://store.steampowered.com/app/7670/) | No signal |
| [Blood II: The Chosen](https://github.com/demonixis/OpenBlood2) | [299050](https://store.steampowered.com/app/299050/) | Build hint |
| [Brotato](https://github.com/minic00pers/TwiceBaked) | [1942280](https://store.steampowered.com/app/1942280/) | No signal |
| [Buckshot Roulette](https://github.com/officialmelon/Buckshot-Roulette-Mobile) | [2835570](https://store.steampowered.com/app/2835570/) | No signal |
| [Bully: Scholarship Edition](https://github.com/KMODs-dev/Bully-Scholarship-Edition-Recompiled-ARM64) | [12200](https://store.steampowered.com/app/12200/) | No signal |
| [Burnout Paradise: The Ultimate Box](https://github.com/zwaetschge/burnout-paradise-android) | [24740](https://store.steampowered.com/app/24740/) | No signal |
| [Caesar III](https://github.com/bvschaik/julius) | [517790](https://store.steampowered.com/app/517790/Caesar_3/) | [buildable](../recipes/517790/build.sh) · guest usage |
| [Call of Duty](https://github.com/Dr3amyBerry/callofrecomp) | [2620](https://store.steampowered.com/app/2620/) | Build hint |
| [Call of Duty: Black Ops 1](https://github.com/Joolace/T5-Jool---Black-Ops-Recomp) | [42700](https://store.steampowered.com/app/42700/) | Build hint |
| [Call of Duty: Black Ops 2](https://github.com/SoldadoGhost/T6Requiem-APK) | [202970](https://store.steampowered.com/app/202970/) | No signal |
| [Call of Duty: Modern Warfare 2](https://github.com/CyberLifeYT/mw2-crossplay) | [10180](https://store.steampowered.com/app/10180/) | Build hint |
| [Cave Story](https://github.com/doukutsu-rs/doukutsu-rs) | [200900](https://store.steampowered.com/app/200900/) | Build hint |
| [Celeste](https://github.com/BelmanteGu/CelesteAndroid) | [504230](https://store.steampowered.com/app/504230/) | No signal |
| [Chris Sawyer's Locomotion](https://github.com/monizb/locomotion-android) | [356430](https://store.steampowered.com/app/356430/) | Build hint |
| [Cities in Motion](https://github.com/Pfahli/OpenCiM) | [73010](https://store.steampowered.com/app/73010/) | No signal |
| [Colin McRae: DiRT 2](https://github.com/poglyadyi/dirt2-android-arm64) | [12840](https://store.steampowered.com/app/12840/) | No signal |
| [Command & Conquer](https://github.com/Cesarus85/Tiberian-Dawn-for-Android-and-Meta-Quest) | [2229830](https://store.steampowered.com/app/2229830/) | Build hint |
| [Command & Conquer: Generals - Zero Hour](https://github.com/MYSOREZ/GeneralsZH-Android-Port) | [2732960](https://store.steampowered.com/app/2732960/) | Build hint |
| [Command & Conquer: Red Alert](https://github.com/Psychoghost/Vanillara_android_port) | [2229840](https://store.steampowered.com/app/2229840/) | Build hint |
| [Command & Conquer: Red Alert 2 - Yuri's Revenge](https://github.com/omarelarab/ra2-engine) | [2229850](https://store.steampowered.com/app/2229850/) | Build hint |
| [Command & Conquer: Tiberian Sun and Firestorm](https://github.com/g0ump45/OpenTS-A) | [2229880](https://store.steampowered.com/app/2229880/) | Build hint |
| [Command and Conquer: Red Alert 3](https://github.com/blackorange-sketch/RA3-Native) | [17480](https://store.steampowered.com/app/17480/) | No signal |
| [Commander Keen Collection](https://github.com/CrossplayGaming/megarocket) | [9180](https://store.steampowered.com/app/9180/) | No signal |
| [Cosmo's Cosmic Adventure](https://github.com/GITitdoneboi/enhanced-cosmo) | [358250](https://store.steampowered.com/app/358250/) | Build hint |
| [Crashday Redline Edition](https://github.com/phys-winner/pc_decomp_cdre) | [508980](https://store.steampowered.com/app/508980/) | No signal |
| [CrossCode](https://github.com/dain98/CrossDroid) | [368340](https://store.steampowered.com/app/368340/) | No signal |
| [Cry Of Fear](https://github.com/SiemON-SMX/xash3d-fwgs-COF) | [223710](https://store.steampowered.com/app/223710/) | No signal |
| [Cs 1.6](https://github.com/FWGS/cs16-client) | [10](https://store.steampowered.com/app/10/) | Build hint |
| [Cyberpunk 2077](https://github.com/xXJSONDeruloXx/cyport-android) | [1091500](https://store.steampowered.com/app/1091500/) | No signal |
| [Darkest Dungeon](https://github.com/KatayR/darkest-dungeon-porter) | [262060](https://store.steampowered.com/app/262060/) | No signal |
| [Dead Estate](https://github.com/zwaetschge/dead-estate-android) | [1484720](https://store.steampowered.com/app/1484720/) | No signal |
| [Dead Island: Definitive Edition](https://github.com/zwaetschge/dead-island-android) | [383150](https://store.steampowered.com/app/383150/) | No signal |
| [Demons with Shotguns](https://github.com/Juanmote/demons-with-shotguns-android-port) | [370940](https://store.steampowered.com/app/370940/) | No signal |
| [Descent](https://github.com/wootbeer/Descent-Android) | [273570](https://store.steampowered.com/app/273570/) | No signal |
| [Descent 2](https://github.com/wootbeer/Descent2-Android) | [273580](https://store.steampowered.com/app/273580/) | No signal |
| [Deus Ex (DX RUST)](https://github.com/Grissyelda/dx-rust) | [6910](https://store.steampowered.com/app/6910/) | Build hint |
| [Devil May Cry 3 Special Edition](https://github.com/nicolasspaiva/dmc3-android) | [6550](https://store.steampowered.com/app/6550/) | No signal |
| [Dispatch](https://github.com/Chebestia/dispatch-tv-port) | [2592160](https://store.steampowered.com/app/2592160/) | No signal |
| [DOOM](https://github.com/fabiangreffrath/crispy-doom) | [2280](https://store.steampowered.com/app/2280/DOOM_1993/) | [buildable](../recipes/2280/build.sh) · guest version |
| [DOOM 3](https://github.com/glKarin/com.n0n3m4.diii4a) | [9050](https://store.steampowered.com/app/9050/) | Build hint |
| [Ecstatica](https://github.com/Thesoim/Ecstatica-1994---Port-Android-) | [4834840](https://store.steampowered.com/app/4834840/) | No signal |
| [Elder Scrolls V : Skyrim](https://github.com/ttom795/Skyrim_Android) | [72850](https://store.steampowered.com/app/72850/) | Build hint |
| [Endless Sky](https://github.com/thewierdnut/endless-mobile) | [404410](https://store.steampowered.com/app/404410/) | Build hint |
| [Factorio](https://github.com/JulioFerrero/pocket-foundry) | [427520](https://store.steampowered.com/app/427520/) | No signal |
| [Fallout](https://github.com/alexbatalov/fallout1-ce) | [38400](https://store.steampowered.com/app/38400/) | Build hint |
| [Fallout 2](https://github.com/imbaner/fallout2-ce-mobile) | [38410](https://store.steampowered.com/app/38410/) | Build hint |
| [Fallout 3 & New Vegas](https://github.com/ttom795/Fallout_Android) | [22370](https://store.steampowered.com/app/22370/) | Build hint |
| [Fallout: New Vegas](https://github.com/ImpulsiveFun/Impulse-FONV) | [22380](https://store.steampowered.com/app/22380/) | No signal |
| [Far Cry 2](https://github.com/zwaetschge/far-cry-2-android) | [19900](https://store.steampowered.com/app/19900/) | Build hint |
| [Far Cry 3](https://github.com/zwaetschge/far-cry-3-android) | [220240](https://store.steampowered.com/app/220240/) | No signal |
| [Fate/stay night REMASTERED](https://github.com/hakobi0/fsnr-native) | [2396980](https://store.steampowered.com/app/2396980/) | No signal |
| [Fear & Hunger](https://github.com/Michu117/fear-decomp) | [1002300](https://store.steampowered.com/app/1002300/) | No signal |
| [Fear and Hunger 2: Termina](https://github.com/Chokage/Fear-and-Hunger-2-Termina-Mobile) | [2171440](https://store.steampowered.com/app/2171440/) | No signal |
| [Fight'N Rage](https://github.com/Juanmote/fightnrage-android) | [674520](https://store.steampowered.com/app/674520/) | No signal |
| [Final Fantasy III (3D Remake)](https://github.com/ausnick2001/OpenFF3-Enhanced) | [239120](https://store.steampowered.com/app/239120/) | No signal |
| [Final Fantasy IX](https://github.com/bhuiyah/ff9-recomp-android) | [377840](https://store.steampowered.com/app/377840/) | No signal |
| [Final Fantasy VI](https://github.com/GeigeeTech/AtmaRecomp) | [382900](https://store.steampowered.com/app/382900/) | No signal |
| [Final Fantasy VII](https://github.com/bhuiyah/ff7-recomp-android) | [39140](https://store.steampowered.com/app/39140/) | No signal |
| [Final Fantasy VIII](https://github.com/bhuiyah/ff8-recomp-android) | [39150](https://store.steampowered.com/app/39150/) | No signal |
| [Five Nights at Freddy's](https://github.com/Maddex712/fnaf-redone-again) | [319510](https://store.steampowered.com/app/319510/) | No signal |
| [Five Nights at Freddy's 2](https://github.com/Maddex712/fnaf2-redone) | [332800](https://store.steampowered.com/app/332800/) | No signal |
| [Five Nights at Freddy's 3](https://github.com/Maddex712/fnaf3-redone) | [354140](https://store.steampowered.com/app/354140/) | No signal |
| [FlatOut2](https://github.com/deivid22srk/flatout2-portmaster) | [2990](https://store.steampowered.com/app/2990/) | No signal |
| [Frostpunk](https://github.com/phys-winner/pc_decomp_frstp) | [323190](https://store.steampowered.com/app/323190/) | No signal |
| [FTL: Faster Than Light (Vortex)](https://github.com/workarcho/vortex) | [212680](https://store.steampowered.com/app/212680/) | No signal |
| [garry's mod](https://github.com/tinsarfal/GDroid) | [4000](https://store.steampowered.com/app/4000/) | No signal |
| [Geometry Dash](https://github.com/teradyte12/OpenDash) | [322170](https://store.steampowered.com/app/322170/) | No signal |
| [Gish](https://github.com/EXL/Gish) | [9500](https://store.steampowered.com/app/9500/) | No signal |
| [God of Thunder](https://github.com/wootbeer/gotandroid) | [738470](https://store.steampowered.com/app/738470/) | No signal |
| [Gothic 1 and Gothic 2](https://github.com/Solessfir/OpenGothic) | [65540](https://store.steampowered.com/app/65540/Gothic_1_Classic/), [39510](https://store.steampowered.com/app/39510/Gothic_II_Gold_Edition/) | Build hint |
| [Grand Theft Auto](https://github.com/armac911/GTA-Classic-Android) | [12170](https://store.steampowered.com/app/12170/) | Build hint |
| [Grand Theft Auto III](https://github.com/codepdbh/re3-android-port-evolved) | [12100](https://store.steampowered.com/app/12100/) | Build hint |
| [Grand Theft Auto V](https://github.com/XHYN-PH/XHYN-V-reborn) | [271590](https://store.steampowered.com/app/271590/) | No signal |
| [Grand Theft Auto: San Andreas](https://github.com/codepdbh/resa-android-evolved) | [12120](https://store.steampowered.com/app/12120/) | Build hint |
| [Grand Theft Auto: Vice City](https://github.com/codepdbh/revc-android-port-evolved) | [12110](https://store.steampowered.com/app/12110/) | Build hint |
| [GTA 2](https://github.com/almost-drowned-rat/Grand-Theft-Auto-2-Recompiled-Android) | [12180](https://store.steampowered.com/app/12180/) | Build hint |
| [Half-Life](https://github.com/harmssi/thor-halflife) | [70](https://store.steampowered.com/app/70/) | No signal |
| [Heroes of Might and Magic V: Tribes of the East](https://github.com/phys-winner/pc_decomp_homm5) | [15370](https://store.steampowered.com/app/15370/) | No signal |
| [Hitman: Blood Money](https://github.com/RobiasTheTieper/open-blood-money) | [6860](https://store.steampowered.com/app/6860/) | Build hint |
| [Hollow Knight](https://github.com/igawa6/dualsouls) | [367520](https://store.steampowered.com/app/367520/) | Build hint |
| [Hollow Knight: Silksong](https://github.com/jakobkhansen/SilksongAndroid) | [1030300](https://store.steampowered.com/app/1030300/) | Build hint |
| [Hylics](https://github.com/NuggerTime/Hylics_Android_Port) | [397740](https://store.steampowered.com/app/397740/) | No signal |
| [Intravenous](https://github.com/Juanmote/intravenous) | [1486630](https://store.steampowered.com/app/1486630/) | No signal |
| [Iter Vehemens as Necem](https://github.com/harminoff/ivan) | [4890840](https://store.steampowered.com/app/4890840/) | Build hint |
| [Kingdoms of Amalur: Re-Reckoning](https://github.com/Mokomis/open-amalur-android) | [1041720](https://store.steampowered.com/app/1041720/) | No signal |
| [Lego Marvel Super Heroes](https://github.com/ttom795/LMS_Android) | [249130](https://store.steampowered.com/app/249130/) | Build hint |
| [Machine Party](https://github.com/Deez-coder/machine-party-android-port) | [4108000](https://store.steampowered.com/app/4108000/) | No signal |
| [Mafia II](https://github.com/VinTeRuS/mafia2-re) | [50130](https://store.steampowered.com/app/50130/) | No signal |
| [Megabonk](https://github.com/martin2844/OpenBonk) | [3405340](https://store.steampowered.com/app/3405340/) | No signal |
| [Metal unit](https://github.com/Juanmote/metal-unit-android) | [1173200](https://store.steampowered.com/app/1173200/) | No signal |
| [Mewgenics](https://github.com/zwaetschge/mewgenics-android) | [686060](https://store.steampowered.com/app/686060/) | No signal |
| [MONOMOON](https://github.com/clankerlicious/monomoon-android-unofficial) | [3285880](https://store.steampowered.com/app/3285880/) | No signal |
| [Mount & Blade: Warband](https://github.com/remixer-dec/MNBTool) | [48700](https://store.steampowered.com/app/48700/) | No signal |
| [Mouse P.I For Hire](https://github.com/cybric7/MouseDroid) | [2416450](https://store.steampowered.com/app/2416450/) | No signal |
| [No, I'm not a Human](https://github.com/zwaetschge/no-im-not-a-human-android) | [3180070](https://store.steampowered.com/app/3180070/) | No signal |
| [Noita](https://github.com/zhouwuqi/noitadroid) | [881100](https://store.steampowered.com/app/881100/) | No signal |
| [Not a hero](https://github.com/Juanmote/Notahero-Android) | [274270](https://store.steampowered.com/app/274270/) | No signal |
| [OpenTTD](https://github.com/pelya/openttd-android) | [1536610](https://store.steampowered.com/app/1536610/OpenTTD/) | Build hint |
| [Outlast](https://github.com/PopeyeP1ay/Outlast-Android) | [238320](https://store.steampowered.com/app/238320/) | No signal |
| [Oxygen Not Included](https://github.com/udarmolota/OxyDroid) | [457140](https://store.steampowered.com/app/457140/) | No signal |
| [Painkiller Black Edition](https://github.com/phys-winner/pc_decomp_pk) | [39530](https://store.steampowered.com/app/39530/) | No signal |
| [Pizza Tower](https://github.com/zwaetschge/pizza-tower-android) | [2231450](https://store.steampowered.com/app/2231450/) | No signal |
| [Post Void](https://github.com/SanGraphic/PostVoidMobile) | [1285670](https://store.steampowered.com/app/1285670/) | No signal |
| [Postal](https://github.com/SDKflux11/Postal1-android) | [232770](https://store.steampowered.com/app/232770/) | No signal |
| [Prehistorik 2](https://github.com/missingno7/pre2_port) | [749140](https://store.steampowered.com/app/749140/) | No signal |
| [Prey](https://github.com/phys-winner/pc_decomp_pr_2k17) | [480490](https://store.steampowered.com/app/480490/) | No signal |
| [Prince of Persia The Two Thrones](https://github.com/Cleverdee/pop-t2t-android) | [13530](https://store.steampowered.com/app/13530/) | No signal |
| [Prince of Persia Warrior Within](https://github.com/Cleverdee/pop-ww-android) | [13500](https://store.steampowered.com/app/13500/) | No signal |
| [Prince of Persia: The Sands of Time](https://github.com/Cleverdee/pop-sot-android) | [13600](https://store.steampowered.com/app/13600/) | No signal |
| [Prison Architect](https://github.com/udarmolota/pridroid) | [233450](https://store.steampowered.com/app/233450/) | No signal |
| [Project Zomboid](https://github.com/udarmolota/zomdroid) | [108600](https://store.steampowered.com/app/108600/) | No signal |
| [Prototype](https://github.com/Nazatric/ProtoDroid) | [10150](https://store.steampowered.com/app/10150/Prototype/) | [buildable](../recipes/10150/build.sh) · steam gameplay |
| [R.E.P.O.](https://github.com/Zhes-20/R.E.P.O.E.V.R) | [3241660](https://store.steampowered.com/app/3241660/) | No signal |
| [Raft](https://github.com/arieco57/raft-recomp) | [648800](https://store.steampowered.com/app/648800/) | No signal |
| [Rain World](https://github.com/BelmanteGu/RainWorldAndroid) | [312520](https://store.steampowered.com/app/312520/) | No signal |
| [Raptor: Call of the Shadows](https://github.com/skynettx/raptor) | [358360](https://store.steampowered.com/app/358360/Raptor_Call_of_the_Shadows_1994_Classic_Edition/) | [buildable](../recipes/358360/build.sh) · guest graphics init |
| [RavenField](https://github.com/Sp4wnE/RavenDroid) | [636480](https://store.steampowered.com/app/636480/) | No signal |
| [Rayman Origins](https://github.com/BelmanteGu/RaymanOriginsPCRecomp) | [207490](https://store.steampowered.com/app/207490/) | No signal |
| [Resident Evil 1](https://github.com/RE4LeonMeow/ResidentEvil1996Android) | [4249100](https://store.steampowered.com/app/4249100/) | Build hint |
| [Resident Evil 2](https://github.com/RetroWave64/re2-recomp) | [4249110](https://store.steampowered.com/app/4249110/) | No signal |
| [Resident Evil 2 (2019)](https://github.com/zwaetschge/resident-evil-2-android) | [883710](https://store.steampowered.com/app/883710/) | No signal |
| [Resident Evil 3: Nemesis](https://github.com/RetroWave64/re3-recomp) | [4249120](https://store.steampowered.com/app/4249120/) | No signal |
| [Resident Evil 5: Gold Edition](https://github.com/PedroCavalcanti-coder/RE5-SteamVersion-RecompAndroid) | [21690](https://store.steampowered.com/app/21690/) | Build hint |
| [Resident Evil 7: Biohazard](https://github.com/XHYN-PH/project-biohazard) | [418370](https://store.steampowered.com/app/418370/) | No signal |
| [Return to Castle Wolfenstein (3DRTCW)](https://github.com/Noneawe/3DsbsRTCW) | [9010](https://store.steampowered.com/app/9010/) | No signal |
| [RimWorld](https://github.com/udarmolota/RimDroid) | [294100](https://store.steampowered.com/app/294100/) | No signal |
| [Rise of the Triad (Rott94)](https://github.com/h4mu/rott94) | [358410](https://store.steampowered.com/app/358410/) | Build hint |
| [RollerCoaster Tycoon 2](https://github.com/OpenRCT2/OpenRCT2) | [285330](https://store.steampowered.com/app/285330/RollerCoaster_Tycoon_2_Triple_Thrill_Pack/) | Build hint |
| [ROTA: Bend Gravity](https://github.com/HarmonyHoney/ROTA) | [1993830](https://store.steampowered.com/app/1993830/) | Build hint |
| [Rune Classic](https://github.com/Mokomis/open-rune) | [210950](https://store.steampowered.com/app/210950/) | Build hint |
| [S.T.A.L.K.E.R.: Shadow of Chernobyl](https://github.com/rolipayr15/OpenXray16-Android-Port) | [4500](https://store.steampowered.com/app/4500/) | Build hint |
| [Schedule I](https://github.com/zwaetschge/schedule-1-android) | [3164500](https://store.steampowered.com/app/3164500/) | No signal |
| [Selaco](https://github.com/danillogical/GZSelaco-android) | [1592280](https://store.steampowered.com/app/1592280/) | Build hint |
| [Serious Sam: The First Encounter](https://github.com/Skyrimus/Serious-Sam-Android) | [41050](https://store.steampowered.com/app/41050/Serious_Sam_The_First_Encounter/) | Build hint |
| [Serious Sam: The Second Encounter](https://github.com/Skyrimus/Serious-Sam-Android) | [41060](https://store.steampowered.com/app/41060/Serious_Sam_The_Second_Encounter/) | Build hint |
| [Shattered Pixel Dungeon](https://github.com/00-Evan/shattered-pixel-dungeon) | [1769170](https://store.steampowered.com/app/1769170/) | No signal |
| [shovel knight treasure trove](https://github.com/BelmanteGu/ShovelKnight-PC) | [250760](https://store.steampowered.com/app/250760/) | No signal |
| [Singularity](https://github.com/cosmo-jar/Singularity-recompiled) | [42670](https://store.steampowered.com/app/42670/) | No signal |
| [Slay the Spire](https://github.com/ModinMobileSTS/SlayTheAmethystModded) | [646570](https://store.steampowered.com/app/646570/) | No signal |
| [Slay the Spire 2](https://github.com/ModinMobileSTS/Sts2MobileLauncher) | [2868840](https://store.steampowered.com/app/2868840/) | No signal |
| [Songs of Syx](https://github.com/shagaabi/SyxDroid) | [1162750](https://store.steampowered.com/app/1162750/) | No signal |
| [Sonic Adventure 2](https://github.com/kittycache9/OpenSA2) | [213610](https://store.steampowered.com/app/213610/) | No signal |
| [Sonic CD](https://github.com/RSDKModding/RSDKv3-Decompilation) | [200940](https://store.steampowered.com/app/200940/) | Build hint |
| [Sonic Mania](https://github.com/RSDKModding/RSDKv5-Decompilation) | [584400](https://store.steampowered.com/app/584400/SONIC_MANIA/) | [buildable](../recipes/584400/build.sh) · steam gameplay |
| [Space Rangers HD: A War Apart](https://github.com/pakompom/SpaceRangersHD_FPC) | [214730](https://store.steampowered.com/app/214730/) | No signal |
| [Space Station 14](https://github.com/SolomonNumb1/space-station-14-mobile) | [1255460](https://store.steampowered.com/app/1255460/) | No signal |
| [Spore](https://github.com/VinTeRuS/spore-re) | [17390](https://store.steampowered.com/app/17390/) | No signal |
| [Star Wars Jedi Knight: Dark Forces II](https://github.com/shinyquagsire23/OpenJKDF2) | [32380](https://store.steampowered.com/app/32380/STAR_WARS_Jedi_Knight_Dark_Forces_II/) | Build hint |
| [Star Wars: Battlefront](https://github.com/KameradIngvarr/battlefront-android-eternal) | [1058020](https://store.steampowered.com/app/1058020/) | No signal |
| [Star Wars: Empire at War](https://github.com/Glenn332/Empire-At-War-Browser-Edition) | [32470](https://store.steampowered.com/app/32470/) | No signal |
| [Starbound](https://github.com/RohanBhattacharyya/oSBM) | [211820](https://store.steampowered.com/app/211820/) | No signal |
| [Stardew Valley](https://github.com/Ekyso/Cinderbox) | [413150](https://store.steampowered.com/app/413150/) | No signal |
| [Street Legal Racing: Redline](https://github.com/nedobylskiy/SLRR_rev) | [497180](https://store.steampowered.com/app/497180/) | No signal |
| [Stronghold Crusaders Stronghold Crusader HD / Extreme HD](https://github.com/phys-winner/pc_decomp_strhld) | [40970](https://store.steampowered.com/app/40970/) | No signal |
| [Supaplex](https://github.com/SlopPort/supaplex-android) | [833140](https://store.steampowered.com/app/833140/) | Build hint |
| [SUPERHOT](https://github.com/zwaetschge/superhot-android) | [322500](https://store.steampowered.com/app/322500/) | No signal |
| [Team Fortress Classic (TF15-Client)](https://github.com/Velaron/tf15-client) | [20](https://store.steampowered.com/app/20/) | Build hint |
| [Terraria](https://github.com/FireworkSky/tML-Pocket-Launcher) | [105600](https://store.steampowered.com/app/105600/) | No signal |
| [The Binding of Isaac](https://github.com/whylurking/IsaacRecomp) | [113200](https://store.steampowered.com/app/113200/) | Build hint |
| [The Cabin Factory](https://github.com/zwaetschge/the-cabin-factory-android) | [3311740](https://store.steampowered.com/app/3311740/) | No signal |
| [The Elder Scrolls II: Daggerfall](https://github.com/Vwing/daggerfall-unity-android) | [1812390](https://store.steampowered.com/app/1812390/The_Elder_Scrolls_II_Daggerfall/) | No signal |
| [The Elder Scrolls III: Morrowind](https://github.com/Andiweli/OpenMW-Android) | [22320](https://store.steampowered.com/app/22320/The_Elder_Scrolls_III_Morrowind_Game_of_the_Year_Edition/) | No signal |
| [The Elder Scrolls IV: Oblivion](https://github.com/ttom795/Oblivion_Android) | [22330](https://store.steampowered.com/app/22330/) | Build hint |
| [The Forest](https://github.com/XHYN-PH/project-peninsula) | [242760](https://store.steampowered.com/app/242760/) | No signal |
| [The Jolly Gang's Misadventures in Africa](https://github.com/base64E/The-Jolly-Gang-s-Misadventures-in-Africa-Android-port) | [1048920](https://store.steampowered.com/app/1048920/) | No signal |
| [The Simpsons: Hit & Run](https://github.com/Carlox33/The-Simpsons-Hit-and-Run-Android) | [4231510](https://store.steampowered.com/app/4231510/) | Build hint |
| [The Sims: Legacy Collection](https://github.com/zwaetschge/sims-legacy-android) | [3314060](https://store.steampowered.com/app/3314060/) | No signal |
| [The Ur-Quan Masters](https://github.com/JHGuitarFreak/UQM-MegaMod-Archived) | [2645580](https://store.steampowered.com/app/2645580/) | No signal |
| [The Void/Tension](https://github.com/phys-winner/pc_decomp_void) | [37000](https://store.steampowered.com/app/37000/) | No signal |
| [Theme Hospital](https://github.com/alanwoolley/CorsixTH-Android) | [2229820](https://store.steampowered.com/app/2229820/) | No signal |
| [Time Gate: Knight's Chase](https://github.com/nayo186/TimeGateClassicReborn) | [781280](https://store.steampowered.com/app/781280/) | No signal |
| [Tomb Raider I-III Remastered Collection](https://github.com/NiceKaleido/Thor-Raider-1-3) | [2478970](https://store.steampowered.com/app/2478970/) | No signal |
| [Torchlight](https://github.com/GreenSwampDweller/torchlight-rekindled) | [41500](https://store.steampowered.com/app/41500/) | Build hint |
| [Trackmania Turbo](https://github.com/zwaetschge/trackmania-turbo-android) | [375900](https://store.steampowered.com/app/375900/) | No signal |
| [Ultima V: Warriors of Destiny](https://github.com/synthwave-pixel/ultima5) | [3067520](https://store.steampowered.com/app/3067520/) | No signal |
| [Ultra Street Fighter IV](https://github.com/BelmanteGu/UltraStreetFighterIVPCRecomp) | [45760](https://store.steampowered.com/app/45760/) | No signal |
| [Unreal](https://github.com/Andiweli/Unreal-Android) | [13250](https://store.steampowered.com/app/13250/) | No signal |
| [Unreal Tournament](https://github.com/Andiweli/UT99-Android) | [13240](https://store.steampowered.com/app/13240/) | No signal |
| [Unreal Tournament 3](https://github.com/phys-winner/pc_decomp_ut3) | [13210](https://store.steampowered.com/app/13210/) | No signal |
| [Valheim](https://github.com/udarmolota/ValDroid) | [892970](https://store.steampowered.com/app/892970/) | No signal |
| [Watch_Dogs](https://github.com/zwaetschge/watch-dogs-android) | [243470](https://store.steampowered.com/app/243470/) | No signal |
| [Wildermyth](https://github.com/hung-eggie-do-covergo/wildermyth-android) | [763890](https://store.steampowered.com/app/763890/) | No signal |
| [Wolfenstein](https://github.com/CheffCorleOne/wolf2009-sp) | [10170](https://store.steampowered.com/app/10170/) | No signal |
| [Wonderful Everyday/Subarashiki Hibi](https://github.com/nurwed/openbgi-subahibi-android) | [658620](https://store.steampowered.com/app/658620/) | Build hint |
| [X-COM: UFO Defense](https://github.com/sfalexrog/openxcom-android) | [7760](https://store.steampowered.com/app/7760/XCOM_UFO_Defense/) | No signal |
| [XIII](https://github.com/sawtoothcurtis/OpenXIII) | [1170760](https://store.steampowered.com/app/1170760/) | Build hint |
| [Zeus: Master of Olympus](https://github.com/mosestyle/ZeusDroid) | [566050](https://store.steampowered.com/app/566050/) | No signal |
| [Zuma Deluxe](https://github.com/astola-studio/ZumaDeluxeAndroid) | [3330](https://store.steampowered.com/app/3330/) | No signal |
| [Abyssal - Deep 3D Remake](https://github.com/TheWWWorm/abyssal) | — | ARM64 ELF observed |
| [AM2R: Another Metroid 2 Remake](https://github.com/PatchDev-AM2ARM/AM2ARM) | — | ARM64 ELF observed |
| [Big Red Racing](https://github.com/BigRedReport/bigredreport) | — | ARM64 ELF observed |
| [Breath of Fire III](https://github.com/kerokline/BreathOfFire3PCPort) | — | ARM64 ELF observed |
| [Caligo Chaser](https://github.com/rubble-za/Caligo-Chaser-DX) | — | AppImage launcher only |
| [Colin McRae Rally 2.0](https://github.com/pablocpas/OpenCMR2) | — | ARM64 ELF observed |
| [Diablo y Hellfire](https://github.com/diasurgical/DevilutionX) | — | ARM64 ELF observed |
| [Dungeon Master (Firestaff)](https://github.com/yeager/firestaff) | — | ARM64 ELF observed |
| [Fun Tracks](https://github.com/Karlos-fr/fun-tracks-recomp-releases) | — | ARM64 ELF observed |
| [FVP engine visual novel (rfvp)](https://github.com/xmoezzz/rfvp) | — | ARM64 ELF observed |
| [Heroes of Might and Magic III](https://github.com/vcmi/vcmi) | — | AppImage launcher only |
| [Heroes of Might and Magic IV](https://github.com/evilHazzarD/ReHoMM4) | — | ARM64 ELF observed |
| [Knytt Stories](https://github.com/youkaicountry/yknytt) | — | ARM64 ELF observed |
| [Koikake](https://github.com/xmoezzz/sena-rs) | — | ARM64 ELF observed |
| [Little Fighter 2 (OpenLF2)](https://github.com/OpenLF2/OpenLF2) | — | ARM64 ELF observed |
| [Magic: The Gathering - Shandalar](https://github.com/b0realis/ShandalarGodot) | — | ARM64 ELF observed |
| [Pokewilds Godot](https://github.com/TryTheSauceBoss/Pokewilds-Godot) | — | ARM64 ELF observed |
| [PokéBonk](https://github.com/CharcherGit/pokebonk-app) | — | AppImage launcher only |
| [RedCat Spookkasteel](https://github.com/NostalgiaRealm/RedCat-Spookkasteel) | — | ARM64 ELF observed |
| [Sid Meier's SimGolf](https://github.com/crspytopgn/opensgolf) | — | ARM64 ELF observed |
| [SiglusEngine visual novel (siglus_rs)](https://github.com/xmoezzz/siglus_rs) | — | ARM64 ELF observed |
| [Silent Hunter](https://github.com/conning-tower/SilentHeritage) | — | ARM64 ELF observed |
| [SimPark](https://github.com/marcinkoza0922/sim-park-port) | — | ARM64 ELF observed |
| [Spelunky Classic](https://github.com/yancharkin/SpelunkyClassicHD) | — | ARM64 ELF observed |
| [Stunts](https://github.com/CommonLoon102/restunts-bb11) | — | ARM64 ELF observed |
| [Tyrian (DOS)](https://github.com/andyvand/opentyrian2000) | — | Filename |
| [Whiplash](https://github.com/FatalDecomp/ROLLER) | — | ARM64 ELF observed |
| [World of Warcraft (WoWee client)](https://github.com/Kelsidavis/WoWee) | — | AppImage launcher only |
| [0ad](https://github.com/Revers-BR/0ad-android-releases) | — | No signal |
| [3D Pinball Space Cadet](https://github.com/fexed/Pinball-on-Android) | — | No signal |
| [A2 Racer II](https://github.com/jjmhalew/A2RacerIIRE) | — | No signal |
| [Abuse](https://github.com/ShadowPilotX/Abuse-Android) | — | No signal |
| [Age of Empires 2 - Age of Kings](https://github.com/Zaydme/openaok) | — | Build hint |
| [Alabaster Dawn CrossCode](https://github.com/moronigranja/alabaster-android) | — | No signal |
| [Alone in the Dark Trilogy + Jack in the Dark](https://github.com/nayo186/AloneInTheDarkClassicReborn) | — | No signal |
| [American McGee's Alice in Wonderland](https://github.com/Player124413/Looking-Glass-android-edition) | — | Build hint |
| [Apeiron](https://github.com/takasky85/classicmacapeiron) | — | Build hint |
| [ARMA: Cold War Assault](https://github.com/CWR-Ports/CWR-Ports) | — | Build hint |
| [Assassin's Creed II](https://github.com/venudinesh/AC2-Recomp) | [33230](https://store.steampowered.com/app/33230/) | No signal |
| [Battle Realms](https://github.com/eendor/battle-realms-recomp) | — | No signal |
| [Betrayal at Kondor](https://github.com/stellargames/bakagain) | — | No signal |
| [Brogue](https://github.com/bilgincoskun/brogue-android-port) | — | No signal |
| [Buckdroid Roulette](https://github.com/Deez-coder/buckdroid-roulette) | — | No signal |
| [Caesar III Enhanced](https://github.com/Keriew/augustus) | [517790](https://store.steampowered.com/app/517790/Caesar_3/) | Build hint |
| [Call of Duty: Black Ops Zombies](https://github.com/SevyW/bo1-zombies-android) | — | Build hint |
| [Carmageddon](https://github.com/armac911/Carmageddon-Android-Port) | — | Build hint |
| [Castle of Illusions Starring Mickey Mouse, Quackshot Starring Donald Duck, World of Illusion Starring Mickey Mouse and D](https://github.com/Darhkfox/MickeyAndDonaldCollection) | — | Build hint |
| [Cave Crawler](https://github.com/Thesoim/Cave-Crawler) | — | No signal |
| [Command & Conquer: Generals - Zero Hour](https://github.com/xlucu/HQ-General) | [2732960](https://store.steampowered.com/app/2732960/) | No signal |
| [Counter-Strike 1.6](https://github.com/Velaron/cs16-client) | [10](https://store.steampowered.com/app/10/) | Build hint |
| [Dark Reign 2](https://github.com/RappuDoggu/Dark-Reign-2-Reigncarnated) | — | Build hint |
| [Darkest Fear](https://github.com/nitanmarcel/darkest-fear-libgdx) | — | No signal |
| [Dave Mirra Freestyle BMX](https://github.com/DenzoNL/open-freestyle-bmx) | — | Build hint |
| [Deus Ex](https://github.com/JMAccorsi/OpenDE-Android) | [6910](https://store.steampowered.com/app/6910/) | Build hint |
| [Diablo 2](https://github.com/N1v0k/D2Android-Releases) | — | No signal |
| [Diablo II: Lord of Destruction](https://github.com/Virtastic/d2-web) | — | No signal |
| [Diablo II: Resurrected](https://github.com/jhaizhou-ops/d2r-mobile) | — | No signal |
| [Discord Times](https://github.com/indicozy/razdor) | — | Build hint |
| [DOOM (Android port)](https://github.com/kmitchel/DoomPixel10XL) | [2280](https://store.steampowered.com/app/2280/DOOM_1993/) | No signal |
| [DOOM (Banana Doom)](https://github.com/CanavarIT/Banana-Doom) | [2280](https://store.steampowered.com/app/2280/DOOM_1993/) | No signal |
| [Dr. Robotnik's Ring Racers](https://github.com/thegreatbbd94-ux/ring-racers-srb2-port) | — | Build hint |
| [Duke Nukem 3D](https://github.com/ivanitos-x/eduke32-android) | — | No signal |
| [Dune 2000](https://github.com/OpenD2K/opend2k) | — | Build hint |
| [Dungeon Keeper](https://github.com/K11MCH1/Endless-Keeper) | — | Build hint |
| [EA Sports Cricket 07](https://github.com/Cleverdee/cricket07-android) | — | No signal |
| [Elf Bowling](https://github.com/AdamLovattDevOps/elfbowling-recomp) | — | Build hint |
| [EmptyEpsilon (Artemis Spaceship Bridge Simulator-style bridge simulator)](https://github.com/daid/EmptyEpsilon) | — | Build hint |
| [Fallout 2 (Fallout 2 CE Mobile)](https://github.com/sirbilliams/Fallout2Ce-Dualscreen-Android) | [38410](https://store.steampowered.com/app/38410/) | Build hint |
| [Faster Than Light](https://github.com/mrmushrooms11/FTLDS) | [212680](https://store.steampowered.com/app/212680/) | No signal |
| [Fear And Hunger](https://github.com/Chokage/Fear-And-Hunger-Android-Application) | [1002300](https://store.steampowered.com/app/1002300/) | No signal |
| [FTL: Faster Than Light](https://github.com/adamkulik/pocket-wormhole) | [212680](https://store.steampowered.com/app/212680/) | No signal |
| [Fury of the Furries](https://github.com/ewing002/fury-of-the-furries-native) | — | No signal |
| [Gates of Skeldal](https://github.com/LukDM/skeldal-android) | — | Build hint |
| [Glider PRO](https://github.com/elasota/Aerofoil) | — | Build hint |
| [Gothic (REGoth)](https://github.com/REGoth-project/REGoth) | [65540](https://store.steampowered.com/app/65540/Gothic_1_Classic/) | Build hint |
| [Grand Theft Auto 2](https://github.com/kasimeka/gta2-re-android) | [12180](https://store.steampowered.com/app/12180/) | No signal |
| [Grand Theft Auto 2](https://github.com/reG2-project/reG2) | [12180](https://store.steampowered.com/app/12180/) | Build hint |
| [Grand Theft Auto 2](https://github.com/VanFug-0107/VSRgta2) | [12180](https://store.steampowered.com/app/12180/) | No signal |
| [Gridrunner++](https://github.com/Frogacuda/Gridrunner-Enhanced-Edition) | — | Build hint |
| [Grief Syndrome](https://github.com/phys-winner/pc_decomp_gs) | — | No signal |
| [GunBound Thor's Hammer (Gunbound Recomp)](https://github.com/guichafy/gunbound-recomp) | — | No signal |
| [Happy Wheels](https://github.com/officialmelon/OpenWheels) | — | Build hint |
| [Heart of Darkness](https://github.com/MaximLopez/HeartOfDarkness-SDL) | — | No signal |
| [Heroes of Might and Magic II](https://github.com/ihhub/fheroes2) | — | Build hint |
| [Hytale](https://github.com/BelmanteGu/HytaleMobile) | — | No signal |
| [Icy Tower](https://github.com/missingno7/icytower_rerecon) | — | Build hint |
| [IGI 2: Covert Strike](https://github.com/rayishere0/IGI-2-Covert-Strike-Android) | — | No signal |
| [Igor: Objetivo Uikokahonia](https://github.com/cyxx/igor) | — | Build hint |
| [Jazz Jackrabbit](https://github.com/AlisterT/openjazz) | — | Build hint |
| [Jazz Jackrabbit 2](https://github.com/deathkiller/jazz2) | — | No signal |
| [Jill of the Jungle 1, 2, and 3](https://github.com/wootbeer/jillandroid) | — | No signal |
| [Jimmy Neutron Vs. Jimmy Negatron](https://github.com/sirbilliams/neutron2-Android) | — | No signal |
| [Jimmy Neutron: Boy Genius](https://github.com/sirbilliams/neutron1-Android) | — | No signal |
| [Juiced](https://github.com/martin2844/juiced) | — | Build hint |
| [Keen Dreams](https://github.com/ReflectionHLE/ReflectionHLE) | — | Build hint |
| [King's Bounty: Glory of Rome](https://github.com/dannyheskett/openbounty) | — | Build hint |
| [Legend of Sword and Fairy, The (a.k.a PAL)](https://github.com/sdlpal/sdlpal) | — | No signal |
| [LEGO Batman: The Videogame](https://github.com/ttom795/LBM_Android) | — | Build hint |
| [LEGO Island](https://github.com/isledecomp/isle-portable) | — | Build hint |
| [LEGO Island](https://github.com/mjkoo/isle-portable) | — | Build hint |
| [LEGO Rock Raiders](https://github.com/robbert229/lrr-portable) | — | Build hint |
| [LegoLand](https://github.com/facundosterzerforino/legoland-port) | — | Build hint |
| [Little Fighter 2.a](https://github.com/SomeoneIsWorking/lf2-port) | — | Build hint |
| [Look Outsidr](https://github.com/Guixs232/Look-Outside-Recomp) | — | No signal |
| [Magic Carpet 2: The Netherworlds](https://github.com/turican0/MagicBalls) | — | No signal |
| [Mahoyo: Witch on the Holy Night](https://github.com/david419kr/mahoyo-steam-android-port) | — | Build hint |
| [Marble Blast Gold](https://github.com/RandomityGuy/MBHaxe) | — | No signal |
| [Medal of Honour: Allied Assualt](https://github.com/cricastrocoli/openmohaa-android) | — | No signal |
| [Mega Man Maker](https://github.com/JayElDragon/Mega-Maker-Android) | — | No signal |
| [Megaman Legends](https://github.com/Drakfix/MML_Modernization-Project) | — | Build hint |
| [Micropolis](https://github.com/ds17f/andropolis) | — | Build hint |
| [Might and Magic VI, Might and Magic VII, Might and Magic VIII](https://github.com/OpenEnroth/OpenEnroth) | — | Build hint |
| [Mind Maze](https://github.com/rainthefrog/mindmaze-port) | — | Build hint |
| [Minecraft](https://github.com/starling-client/starling) | — | Build hint |
| [Minecraft: Java Edition](https://github.com/GoyDevv/Horizon-Android) | — | Build hint |
| [Minecraft: Java Edition (Ferrite)](https://github.com/razlua/horizon-ios) | — | Build hint |
| [Minecraft: Java Edition (Meridian)](https://github.com/10yukine/meridian) | — | Build hint |
| [Monster Hunter Generations Ultimate](https://github.com/morerokk/MHGURecomp) | — | Build hint |
| [MVP Baseball 2005](https://github.com/alexsharkey32-cyber/mvp2005-recomp-releases) | — | No signal |
| [Nanosaur](https://github.com/firestarter1996/Droidosaur) | — | Build hint |
| [Need for Speed III: Hot Pursuit](https://github.com/ZloiKILLER/nfs3recompiled-android) | — | Build hint |
| [Need for Speed: Carbon](https://github.com/codepdbh/nfscarbonpc-androidevolved) | — | Build hint |
| [Need for Speed: Most Wanted](https://github.com/codepdbh/nfsmw-android) | — | Build hint |
| [Need for Speed: Underground](https://github.com/codepdbh/nfsu1-recompiled) | — | Build hint |
| [Need for Speed: Underground 2](https://github.com/codepdbh/nfsu2-recompiled) | — | Build hint |
| [NetHack](https://github.com/fancypantalons/Amphitere) | — | No signal |
| [OpenBGI (Buriko General Interpreter engine)](https://github.com/Cytlan/openbgi) | — | Build hint |
| [Operation Carnage](https://github.com/wootbeer/opcarnagedecomp) | — | Build hint |
| [Outlast](https://github.com/VinTeRuS/outlast-re) | [238320](https://store.steampowered.com/app/238320/) | No signal |
| [Outlast](https://github.com/zwaetschge/outlast-android) | [238320](https://store.steampowered.com/app/238320/) | No signal |
| [OutRun 2006 Coast 2 Coast](https://github.com/dmillerzx/outrun2-decomp) | — | Build hint |
| [Passage](https://github.com/judooochp/Passage_Android) | — | Build hint |
| [Penumbra and the Castle of Shadows](https://github.com/IvanCvetanovic/Penumbra-and-the-Castle-of-Shadows-Enhanced) | — | Build hint |
| [Pinball Fantasies](https://github.com/voobrazimoe/pinball-fantasies-native) | — | No signal |
| [Pinball Fantasies](https://github.com/wootbeer/pbfandroid) | — | No signal |
| [Poke Rogue](https://github.com/PokeRogue-Offline/pokerogue-offline) | — | No signal |
| [Pokeborne](https://github.com/JayElDragon/Pokeborne-Android) | — | No signal |
| [PokéDefense](https://github.com/JayElDragon/pokedefense-android) | — | Incomplete |
| [Pokémon Survivors](https://github.com/JayElDragon/poke-survivor) | — | No signal |
| [Prince of Persia (SDLPoP)](https://github.com/mgrz18/sdlpop-android) | — | No signal |
| [Prince of Persia Trilogy](https://github.com/dekamaru/openjade) | — | No signal |
| [Project I.G.I: I'm Going In](https://github.com/rayishere0/Project-IGI-Android-Port) | — | No signal |
| [Ragnarok Battle Offline](https://github.com/nightmoon-kill/RBO-Android-Ports) | — | No signal |
| [Rollerbot: A Time Journey](https://github.com/sirbilliams/Rollerbot-Android) | — | Build hint |
| [Scorched3D](https://github.com/kinopiowarrior/Scorched3D-Android-Remix) | — | Build hint |
| [ShortLine](https://github.com/konovalov-aleks/reSL) | — | Build hint |
| [Silent Hill 3](https://github.com/heathercherymason-beep/SH3AndroidEvolved) | — | No signal |
| [Skipper and Skeeto in Pretpark](https://github.com/jjmhalew/SkipperRE) | — | No signal |
| [SkyRoads](https://github.com/cpinan/godot-skyroads) | — | No signal |
| [Sonic 3 & Knuckles](https://github.com/Eukaryot/sonic3air) | — | No signal |
| [Sonic Classics](https://github.com/awkto/sonic123-mobile) | — | No signal |
| [Sonic Nexus (2008 demo)](https://github.com/Moonfire2560/RSDKv2-Decompilation-OUYA) | — | Build hint |
| [Sonic R](https://github.com/ZinexDa/sonic-r-android) | — | No signal |
| [Sonic Robo Blast 2](https://github.com/bitten2up/SRB2-Android) | — | Build hint |
| [Sonic the Hedgehog](https://github.com/RSDKModding/RSDKv4-Decompilation) | — | Build hint |
| [Spelunky Classic (Spelunky PSP)](https://github.com/dbeef/spelunky-psp) | — | Build hint |
| [Spider-Man 2](https://github.com/Player124413/spider-man-2-pc-edition-recomp) | — | Build hint |
| [Spongebob Employee of The Month](https://github.com/sirbilliams/SpongebobEOTM-Android) | — | No signal |
| [Star Trek: Elite Force II](https://github.com/imjustadudegamer/Provenance-Elite-Force-II-decomp-Android-linux) | — | No signal |
| [Star Trek: Klingon Honor Guard](https://github.com/imjustadudegamer/Klingon-Honor-GUARD-Android-Linux) | — | No signal |
| [Star Trek: Voyager - Elite Force](https://github.com/imjustadudegamer/VoyagerSP-Android) | — | No signal |
| [StarCraft + Broodwars](https://github.com/kinopiowarrior/StarDroid) | — | No signal |
| [Streets of Rage Remake](https://github.com/Juanmote/sorr-android) | — | No signal |
| [Super Mario War](https://github.com/doctormajid7-ux/supermariowar-android-2Pdualscreen) | — | Build hint |
| [Super Star Trek Meets 25th Anniversary](https://github.com/JeodC/SuperStarTrek25thGMS) | — | No signal |
| [Sword Heroes' Fate](https://github.com/Upwinded/JXQY-all-in-one) | — | Build hint |
| [System Shock](https://github.com/raposomiguel50/system-shock-android) | — | No signal |
| [Tails Adventure](https://github.com/mechakotik/tails-adventure) | — | Build hint |
| [Techmino](https://github.com/26F-Studio/Techmino) | — | No signal |
| [The Elder Scrolls III: Morrowind (OpenMW for Android)](https://github.com/xyzz/openmw-android) | [22320](https://store.steampowered.com/app/22320/The_Elder_Scrolls_III_Morrowind_Game_of_the_Year_Edition/) | No signal |
| [The Settlers](https://github.com/Pyrdacor/freeserf.net) | — | No signal |
| [The Settlers II: Gold Edition](https://github.com/fthomys/ReSettlered2) | — | Build hint |
| [The Settlers III](https://github.com/dos-ise/settlers-remake) | — | No signal |
| [The Settlers III (JSettlers)](https://github.com/paulwedeck/settlers-remake) | — | No signal |
| [The Sims 2](https://github.com/phys-winner/pc_decomp_ts2) | — | No signal |
| [Theme Hospital](https://github.com/mrmushrooms11/themehospitalthor) | [2229820](https://store.steampowered.com/app/2229820/) | No signal |
| [Therapy with Dr Albert Kruger](https://github.com/Unkzittys/TherapyWithDrAlbertKrueger_AndroidPort) | — | No signal |
| [Thief: The Dark Project](https://github.com/inkmaker-droid/darkengine) | — | Build hint |
| [Touhou Koumakyou ~ the Embodiment of Scarlet Devil (netplay)](https://github.com/cardanawandra/th06) | — | No signal |
| [Transformers: The Game](https://github.com/sindufha/transformers-the-game-recomp) | — | No signal |
| [Tristan](https://github.com/ewing002/tristan-port) | — | Build hint |
| [Tōhō 6: The Embodiment of Scarlet Devil](https://github.com/CNTianQi233/th06-sdl2) | — | Build hint |
| [Tōhō 8: Imperishable Night](https://github.com/kauri-off/th08-rs) | — | Build hint |
| [Ultima Online](https://github.com/MobileUO/MobileUO) | — | No signal |
| [Ultima VII](https://github.com/exult/exult) | — | Build hint |
| [Ultimate Spider-Man (2005)](https://github.com/deivid22srk/Ultimate_Spider_Man_Android) | — | Build hint |
| [Unciv](https://github.com/yairm210/Unciv) | — | No signal |
| [UnNetHack](https://github.com/gurrhack/UnNetHack-Android) | — | Build hint |
| [Urban Assault](https://github.com/eightiesjapan/DroidUA) | — | No signal |
| [Vakantie racer](https://github.com/larsvanbuuren/vakantieracer-android) | — | No signal |
| [WACCA Reverse](https://github.com/Decycle/Lily) | — | Build hint |
| [Wacki: Kosmiczna rozgrywka](https://github.com/mszula/wacki) | — | Build hint |
| [Warcraft 3](https://github.com/nikoltu/W3AndroidEngine) | — | No signal |
| [Warcraft II: Battle.net Edition (with Beyond the Dark Portal)](https://github.com/nlwstein/tidewater) | — | Build hint |
| [Warcraft II: Remastered](https://github.com/nikoltu/WargusHD-android) | — | Build hint |
| [Warcraft II: Tides of Darkness](https://github.com/blairisme/warcraft) | — | No signal |
| [Warning Forever Plus](https://github.com/okeBUDDY/wf-plus) | — | Build hint |
| [White Album 2](https://github.com/dorakyuraduang/whitealbum2-Android) | — | No signal |
| [White Album 2](https://github.com/codescv/wa2port) | — | No signal |
| [WHITE ALBUM 2](https://github.com/arewhyand/white-album-2-mobile-port) | — | No signal |
| [Wolfenstein 3D](https://github.com/CanavarIT/WOlfhound3D) | [2270](https://store.steampowered.com/app/2270/Wolfenstein_3D/) | No signal |
| [Wolfenstein RPG](https://github.com/sandstranger/com.mobilerpgpack.phone) | — | Build hint |
| [Woody Woodpecker: Escape from Buzz Buzzard Park](https://github.com/jjmhalew/WoodyRE) | — | No signal |
| [World of Warcraft Forever](https://github.com/Jreese702/DS-Forever) | — | No signal |
| [X-men Legends II: Rise of Apocalypse](https://github.com/SomeoneIsWorking/xmen2) | — | Build hint |
| [Yu-Gi-Oh! Power of Chaos](https://github.com/Johanfer12/Yu-Gi-Oh-Power-of-Chaos-Remake) | — | No signal |
| [YU-NO: A Girl Who Chants Love at the Bound of this World](https://github.com/fiksr/yuno-android) | — | No signal |
| [Zelda: Dungeons of Infinity and Beyond](https://github.com/JayElDragon/Zelda-Dungeons-Of-Infinity-Android) | — | No signal |
| [Zeliard](https://github.com/awkto/zeliard-decomp) | — | No signal |
| [ZZT](https://github.com/kerryhigh/zzt-android) | — | No signal |
