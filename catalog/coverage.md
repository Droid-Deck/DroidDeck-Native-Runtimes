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
| [Quake](https://github.com/marcinkoza0922/quake-source-port) | [2310](https://store.steampowered.com/app/2310/Quake/) | [importable](../recipes/2310/build.sh) · guest data prompt |
| [SeaDogs: To Each His Own](https://github.com/maxyo/seawolves) | [223330](https://store.steampowered.com/app/223330/Sea_Dogs_To_Each_His_Own/) | ARM64 ELF observed |
| [Titanic: Adventure Out of Time](https://github.com/itskenny0/titanic-godot) | [785480](https://store.steampowered.com/app/785480/Titanic_Adventure_Out_Of_Time/) | ARM64 ELF observed |
| [Wolfenstein 3D (ECWolf)](https://github.com/ECWolfEngine/ECWolf) | [2270](https://store.steampowered.com/app/2270/Wolfenstein_3D/) | ARM64 ELF observed |
| [Caesar III](https://github.com/bvschaik/julius) | [517790](https://store.steampowered.com/app/517790/Caesar_3/) | [buildable](../recipes/517790/build.sh) · guest usage |
| [DOOM](https://github.com/fabiangreffrath/crispy-doom) | [2280](https://store.steampowered.com/app/2280/DOOM_1993/) | [buildable](../recipes/2280/build.sh) · guest version |
| [Gothic 1 and Gothic 2](https://github.com/Solessfir/OpenGothic) | [65540](https://store.steampowered.com/app/65540/Gothic_1_Classic/), [39510](https://store.steampowered.com/app/39510/Gothic_II_Gold_Edition/) | Build hint |
| [OpenTTD](https://github.com/pelya/openttd-android) | [1536610](https://store.steampowered.com/app/1536610/OpenTTD/) | Build hint |
| [Prototype](https://github.com/Nazatric/ProtoDroid) | [10150](https://store.steampowered.com/app/10150/Prototype/) | [buildable](../recipes/10150/build.sh) · steam gameplay |
| [Raptor: Call of the Shadows](https://github.com/skynettx/raptor) | [358360](https://store.steampowered.com/app/358360/Raptor_Call_of_the_Shadows_1994_Classic_Edition/) | [buildable](../recipes/358360/build.sh) · guest graphics init |
| [RollerCoaster Tycoon 2](https://github.com/OpenRCT2/OpenRCT2) | [285330](https://store.steampowered.com/app/285330/RollerCoaster_Tycoon_2_Triple_Thrill_Pack/) | Build hint |
| [Serious Sam: The First Encounter](https://github.com/Skyrimus/Serious-Sam-Android) | [41050](https://store.steampowered.com/app/41050/Serious_Sam_The_First_Encounter/) | Build hint |
| [Serious Sam: The Second Encounter](https://github.com/Skyrimus/Serious-Sam-Android) | [41060](https://store.steampowered.com/app/41060/Serious_Sam_The_Second_Encounter/) | Build hint |
| [Sonic Mania](https://github.com/RSDKModding/RSDKv5-Decompilation) | [584400](https://store.steampowered.com/app/584400/SONIC_MANIA/) | [buildable](../recipes/584400/build.sh) · steam gameplay |
| [Star Wars Jedi Knight: Dark Forces II](https://github.com/shinyquagsire23/OpenJKDF2) | [32380](https://store.steampowered.com/app/32380/STAR_WARS_Jedi_Knight_Dark_Forces_II/) | Build hint |
| [The Elder Scrolls II: Daggerfall](https://github.com/Vwing/daggerfall-unity-android) | [1812390](https://store.steampowered.com/app/1812390/The_Elder_Scrolls_II_Daggerfall/) | No signal |
| [The Elder Scrolls III: Morrowind](https://github.com/Andiweli/OpenMW-Android) | [22320](https://store.steampowered.com/app/22320/The_Elder_Scrolls_III_Morrowind_Game_of_the_Year_Edition/) | No signal |
| [X-COM: UFO Defense](https://github.com/sfalexrog/openxcom-android) | [7760](https://store.steampowered.com/app/7760/XCOM_UFO_Defense/) | No signal |
| [Abyssal - Deep 3D Remake](https://github.com/TheWWWorm/abyssal) | — | ARM64 ELF observed |
| [AM2R: Another Metroid 2 Remake](https://github.com/PatchDev-AM2ARM/AM2R-Autopatcher-Android) | — | ARM64 ELF observed |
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
| [Plants vs. Zombies](https://github.com/wszqkzqk/PvZ-Portable) | — | ARM64 ELF observed |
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
| [A Hat in Time](https://github.com/zwaetschge/hatintime-android) | — | No signal |
| [A short hike](https://github.com/Juanmote/a-short-hike-android) | — | No signal |
| [A2 Racer II](https://github.com/jjmhalew/A2RacerIIRE) | — | No signal |
| [Abuse](https://github.com/ShadowPilotX/Abuse-Android) | — | No signal |
| [Against the Storm](https://github.com/udarmolota/StormDroid) | — | No signal |
| [Age of Empires 2 - Age of Kings](https://github.com/Zaydme/openaok) | — | Build hint |
| [Age of Empires II: HD Edition](https://github.com/Dreamaker12313/OpenAok-HD) | — | Build hint |
| [Airborne Ranger](https://github.com/xor2003/airborn-ranger) | — | No signal |
| [Akane](https://github.com/Juanmote/akane-android) | — | No signal |
| [Alabaster Dawn CrossCode](https://github.com/moronigranja/alabaster-android) | — | No signal |
| [Alone in the Dark Trilogy + Jack in the Dark](https://github.com/nayo186/AloneInTheDarkClassicReborn) | — | No signal |
| [American McGee's Alice in Wonderland](https://github.com/Player124413/Looking-Glass-android-edition) | — | Build hint |
| [Apeiron](https://github.com/takasky85/classicmacapeiron) | — | Build hint |
| [ARMA: Cold War Assault](https://github.com/CWR-Ports/CWR-Ports) | — | Build hint |
| [Army Men RTS Evolved](https://github.com/codepdbh/army-men-rts-android-evolved) | — | No signal |
| [Assassin's Creed II](https://github.com/zwaetschge/assassins-creed-2-android) | — | No signal |
| [Assassin's Creed II](https://github.com/venudinesh/AC2-Recomp) | — | No signal |
| [Assassin's Creed: Brotherhood](https://github.com/zwaetschge/assassins-creed-brotherhood-android) | — | No signal |
| [Assassin's Creed: Director's Cut](https://github.com/zwaetschge/assassins-creed-android) | — | No signal |
| [Assassin's Creed: Revelations](https://github.com/zwaetschge/assassins-creed-revelations-android) | — | No signal |
| [Balatro](https://github.com/rosbean/balatro-dualscreen) | — | No signal |
| [Baldur's Gate 3](https://github.com/zwaetschge/baldurs-gate-3-android) | — | No signal |
| [Banished](https://github.com/fran-cap/OpenBA) | — | Build hint |
| [Barony](https://github.com/DifferentNet/barony-android-port) | — | Build hint |
| [Batman: Arkham City GOTY](https://github.com/Plastiquewind/BatmanArkhamCityRecomp) | — | No signal |
| [Battle Realms](https://github.com/eendor/battle-realms-recomp) | — | No signal |
| [Betrayal at Kondor](https://github.com/stellargames/bakagain) | — | No signal |
| [Bioshock](https://github.com/phys-winner/pc_decomp_bs1) | — | No signal |
| [Blood II: The Chosen](https://github.com/demonixis/OpenBlood2) | — | Build hint |
| [Brogue](https://github.com/bilgincoskun/brogue-android-port) | — | No signal |
| [Brotato](https://github.com/minic00pers/TwiceBaked) | — | No signal |
| [Buckdroid Roulette](https://github.com/Deez-coder/buckdroid-roulette) | — | No signal |
| [Buckshot Roulette](https://github.com/officialmelon/Buckshot-Roulette-Mobile) | — | No signal |
| [Bully: Scholarship Edition](https://github.com/KMODs-dev/Bully-Scholarship-Edition-Recompiled-ARM64) | — | No signal |
| [Burnout Paradise: The Ultimate Box](https://github.com/zwaetschge/burnout-paradise-android) | — | No signal |
| [Caesar III Enhanced](https://github.com/Keriew/augustus) | — | Build hint |
| [Call of Duty](https://github.com/Dr3amyBerry/callofrecomp) | — | Build hint |
| [Call of Duty: Black Ops 1](https://github.com/Joolace/T5-Jool---Black-Ops-Recomp) | — | Build hint |
| [Call of Duty: Black Ops 2](https://github.com/SoldadoGhost/T6Requiem-APK) | — | No signal |
| [Call of Duty: Black Ops Zombies](https://github.com/SevyW/bo1-zombies-android) | — | Build hint |
| [Call of Duty: Modern Warfare 2](https://github.com/CyberLifeYT/mw2-crossplay) | — | Build hint |
| [Carmageddon](https://github.com/armac911/Carmageddon-Android-Port) | — | Build hint |
| [Castle of Illusions Starring Mickey Mouse, Quackshot Starring Donald Duck, World of Illusion Starring Mickey Mouse and D](https://github.com/Darhkfox/MickeyAndDonaldCollection) | — | Build hint |
| [Cave Crawler](https://github.com/Thesoim/Cave-Crawler) | — | No signal |
| [Cave Story](https://github.com/doukutsu-rs/doukutsu-rs) | — | Build hint |
| [Celeste](https://github.com/BelmanteGu/CelesteAndroid) | — | No signal |
| [Chris Sawyer's Locomotion](https://github.com/monizb/locomotion-android) | — | Build hint |
| [Cities in Motion](https://github.com/Pfahli/OpenCiM) | — | No signal |
| [Colin McRae: DiRT 2](https://github.com/poglyadyi/dirt2-android-arm64) | — | No signal |
| [Command & Conquer](https://github.com/Cesarus85/Tiberian-Dawn-for-Android-and-Meta-Quest) | — | Build hint |
| [Command & Conquer: Generals - Zero Hour](https://github.com/xlucu/HQ-General) | — | No signal |
| [Command & Conquer: Generals - Zero Hour](https://github.com/MYSOREZ/GeneralsZH-Android-Port) | — | Build hint |
| [Command & Conquer: Red Alert](https://github.com/Psychoghost/Vanillara_android_port) | — | Build hint |
| [Command & Conquer: Red Alert 2 - Yuri's Revenge](https://github.com/omarelarab/ra2-engine) | — | Build hint |
| [Command & Conquer: Tiberian Sun and Firestorm](https://github.com/g0ump45/OpenTS-A) | — | Build hint |
| [Command and Conquer: Red Alert 3](https://github.com/blackorange-sketch/RA3-Native) | — | No signal |
| [Commander Keen Collection](https://github.com/CrossplayGaming/megarocket) | — | No signal |
| [Cosmo's Cosmic Adventure](https://github.com/GITitdoneboi/enhanced-cosmo) | — | Build hint |
| [Counter-Strike 1.6](https://github.com/Velaron/cs16-client) | — | Build hint |
| [Crashday Redline Edition](https://github.com/phys-winner/pc_decomp_cdre) | — | No signal |
| [CrossCode](https://github.com/dain98/CrossDroid) | — | No signal |
| [Cry Of Fear](https://github.com/SiemON-SMX/xash3d-fwgs-COF) | — | No signal |
| [Cs 1.6](https://github.com/FWGS/cs16-client) | — | Build hint |
| [Cyberpunk 2077](https://github.com/xXJSONDeruloXx/cyport-android) | — | No signal |
| [Dark Reign 2](https://github.com/RappuDoggu/Dark-Reign-2-Reigncarnated) | — | Build hint |
| [Darkest Dungeon](https://github.com/KatayR/darkest-dungeon-porter) | — | No signal |
| [Darkest Fear](https://github.com/nitanmarcel/darkest-fear-libgdx) | — | No signal |
| [Dave Mirra Freestyle BMX](https://github.com/DenzoNL/open-freestyle-bmx) | — | Build hint |
| [Dead Estate](https://github.com/zwaetschge/dead-estate-android) | — | No signal |
| [Dead Island: Definitive Edition](https://github.com/zwaetschge/dead-island-android) | — | No signal |
| [Demons with Shotguns](https://github.com/Juanmote/demons-with-shotguns-android-port) | — | No signal |
| [Descent](https://github.com/wootbeer/Descent-Android) | — | No signal |
| [Descent 2](https://github.com/wootbeer/Descent2-Android) | — | No signal |
| [Deus Ex](https://github.com/JMAccorsi/OpenDE-Android) | — | Build hint |
| [Deus Ex (DX RUST)](https://github.com/Grissyelda/dx-rust) | — | Build hint |
| [Devil May Cry 3 Special Edition](https://github.com/nicolasspaiva/dmc3-android) | — | No signal |
| [Diablo 2](https://github.com/N1v0k/D2Android-Releases) | — | No signal |
| [Diablo II: Lord of Destruction](https://github.com/Virtastic/d2-web) | — | No signal |
| [Diablo II: Resurrected](https://github.com/jhaizhou-ops/d2r-mobile) | — | No signal |
| [Discord Times](https://github.com/indicozy/razdor) | — | Build hint |
| [Dispatch](https://github.com/Chebestia/dispatch-tv-port) | — | No signal |
| [DOOM (Android port)](https://github.com/kmitchel/DoomPixel10XL) | — | No signal |
| [DOOM (Banana Doom)](https://github.com/CanavarIT/Banana-Doom) | — | No signal |
| [DOOM 3](https://github.com/glKarin/com.n0n3m4.diii4a) | — | Build hint |
| [Dr. Robotnik's Ring Racers](https://github.com/thegreatbbd94-ux/ring-racers-srb2-port) | — | Build hint |
| [Duke Nukem 3D](https://github.com/ivanitos-x/eduke32-android) | — | No signal |
| [Dune 2000](https://github.com/OpenD2K/opend2k) | — | Build hint |
| [Dungeon Keeper](https://github.com/K11MCH1/Endless-Keeper) | — | Build hint |
| [EA Sports Cricket 07](https://github.com/Cleverdee/cricket07-android) | — | No signal |
| [Ecstatica](https://github.com/Thesoim/Ecstatica-1994---Port-Android-) | — | No signal |
| [Elder Scrolls V : Skyrim](https://github.com/ttom795/Skyrim_Android) | — | Build hint |
| [Elf Bowling](https://github.com/AdamLovattDevOps/elfbowling-recomp) | — | Build hint |
| [EmptyEpsilon (Artemis Spaceship Bridge Simulator-style bridge simulator)](https://github.com/daid/EmptyEpsilon) | — | Build hint |
| [Endless Sky](https://github.com/thewierdnut/endless-mobile) | — | Build hint |
| [Factorio](https://github.com/JulioFerrero/pocket-foundry) | — | No signal |
| [Fallout](https://github.com/alexbatalov/fallout1-ce) | — | Build hint |
| [Fallout 2](https://github.com/imbaner/fallout2-ce-mobile) | — | Build hint |
| [Fallout 2 (Fallout 2 CE Mobile)](https://github.com/sirbilliams/Fallout2Ce-Dualscreen-Android) | — | Build hint |
| [Fallout 3 & New Vegas](https://github.com/ttom795/Fallout_Android) | — | Build hint |
| [Fallout: New Vegas](https://github.com/ImpulsiveFun/Impulse-FONV) | — | No signal |
| [Far Cry 2](https://github.com/zwaetschge/far-cry-2-android) | — | Build hint |
| [Far Cry 3](https://github.com/zwaetschge/far-cry-3-android) | — | No signal |
| [Faster Than Light](https://github.com/mrmushrooms11/FTLDS) | — | No signal |
| [Fate/stay night REMASTERED](https://github.com/hakobi0/fsnr-native) | — | No signal |
| [Fear & Hunger](https://github.com/Michu117/fear-decomp) | — | No signal |
| [Fear And Hunger](https://github.com/Chokage/Fear-And-Hunger-Android-Application) | — | No signal |
| [Fear and Hunger 2: Termina](https://github.com/Chokage/Fear-and-Hunger-2-Termina-Mobile) | — | No signal |
| [Fight'N Rage](https://github.com/Juanmote/fightnrage-android) | — | No signal |
| [Final Fantasy III (3D Remake)](https://github.com/ausnick2001/OpenFF3-Enhanced) | — | No signal |
| [Final Fantasy IX](https://github.com/bhuiyah/ff9-recomp-android) | — | No signal |
| [Final Fantasy VI](https://github.com/GeigeeTech/AtmaRecomp) | — | No signal |
| [Final Fantasy VII](https://github.com/bhuiyah/ff7-recomp-android) | — | No signal |
| [Final Fantasy VIII](https://github.com/bhuiyah/ff8-recomp-android) | — | No signal |
| [Five Nights at Freddy's](https://github.com/Maddex712/fnaf-redone-again) | — | No signal |
| [Five Nights at Freddy's 2](https://github.com/Maddex712/fnaf2-redone) | — | No signal |
| [Five Nights at Freddy's 3](https://github.com/Maddex712/fnaf3-redone) | — | No signal |
| [FlatOut2](https://github.com/deivid22srk/flatout2-portmaster) | — | No signal |
| [Frostpunk](https://github.com/phys-winner/pc_decomp_frstp) | — | No signal |
| [FTL: Faster Than Light](https://github.com/adamkulik/pocket-wormhole) | — | No signal |
| [FTL: Faster Than Light (Vortex)](https://github.com/workarcho/vortex) | — | No signal |
| [Fury of the Furries](https://github.com/ewing002/fury-of-the-furries-native) | — | No signal |
| [garry's mod](https://github.com/tinsarfal/GDroid) | — | No signal |
| [Gates of Skeldal](https://github.com/LukDM/skeldal-android) | — | Build hint |
| [Geometry Dash](https://github.com/teradyte12/OpenDash) | — | No signal |
| [Gish](https://github.com/EXL/Gish) | — | No signal |
| [Glider PRO](https://github.com/elasota/Aerofoil) | — | Build hint |
| [God of Thunder](https://github.com/wootbeer/gotandroid) | — | No signal |
| [Gothic (REGoth)](https://github.com/REGoth-project/REGoth) | — | Build hint |
| [Grand Theft Auto](https://github.com/armac911/GTA-Classic-Android) | — | Build hint |
| [Grand Theft Auto 2](https://github.com/kasimeka/gta2-re-android) | — | No signal |
| [Grand Theft Auto 2](https://github.com/reG2-project/reG2) | — | Build hint |
| [Grand Theft Auto 2](https://github.com/VanFug-0107/VSRgta2) | — | No signal |
| [Grand Theft Auto III](https://github.com/codepdbh/re3-android-port-evolved) | — | Build hint |
| [Grand Theft Auto V](https://github.com/XHYN-PH/XHYN-V-reborn) | — | No signal |
| [Grand Theft Auto: San Andreas](https://github.com/codepdbh/resa-android-evolved) | — | Build hint |
| [Grand Theft Auto: Vice City](https://github.com/codepdbh/revc-android-port-evolved) | — | Build hint |
| [Gridrunner++](https://github.com/Frogacuda/Gridrunner-Enhanced-Edition) | — | Build hint |
| [Grief Syndrome](https://github.com/phys-winner/pc_decomp_gs) | — | No signal |
| [GTA 2](https://github.com/almost-drowned-rat/Grand-Theft-Auto-2-Recompiled-Android) | — | Build hint |
| [GunBound Thor's Hammer (Gunbound Recomp)](https://github.com/guichafy/gunbound-recomp) | — | No signal |
| [Half-Life](https://github.com/harmssi/thor-halflife) | — | No signal |
| [Happy Wheels](https://github.com/officialmelon/OpenWheels) | — | Build hint |
| [Heart of Darkness](https://github.com/MaximLopez/HeartOfDarkness-SDL) | — | No signal |
| [Heroes of Might and Magic II](https://github.com/ihhub/fheroes2) | — | Build hint |
| [Heroes of Might and Magic V: Tribes of the East](https://github.com/phys-winner/pc_decomp_homm5) | — | No signal |
| [Hitman: Blood Money](https://github.com/RobiasTheTieper/open-blood-money) | — | Build hint |
| [Hollow Knight](https://github.com/igawa6/dualsouls) | — | Build hint |
| [Hollow Knight: Silksong](https://github.com/jakobkhansen/SilksongAndroid) | — | Build hint |
| [Hylics](https://github.com/NuggerTime/Hylics_Android_Port) | — | No signal |
| [Hytale](https://github.com/BelmanteGu/HytaleMobile) | — | No signal |
| [Icy Tower](https://github.com/missingno7/icytower_rerecon) | — | Build hint |
| [IGI 2: Covert Strike](https://github.com/rayishere0/IGI-2-Covert-Strike-Android) | — | No signal |
| [Igor: Objetivo Uikokahonia](https://github.com/cyxx/igor) | — | Build hint |
| [Intravenous](https://github.com/Juanmote/intravenous) | — | No signal |
| [Iter Vehemens as Necem](https://github.com/harminoff/ivan) | — | Build hint |
| [Jazz Jackrabbit](https://github.com/AlisterT/openjazz) | — | Build hint |
| [Jazz Jackrabbit 2](https://github.com/deathkiller/jazz2) | — | No signal |
| [Jill of the Jungle 1, 2, and 3](https://github.com/wootbeer/jillandroid) | — | No signal |
| [Jimmy Neutron Vs. Jimmy Negatron](https://github.com/sirbilliams/neutron2-Android) | — | No signal |
| [Jimmy Neutron: Boy Genius](https://github.com/sirbilliams/neutron1-Android) | — | No signal |
| [Juiced](https://github.com/martin2844/juiced) | — | Build hint |
| [Keen Dreams](https://github.com/ReflectionHLE/ReflectionHLE) | — | Build hint |
| [King's Bounty: Glory of Rome](https://github.com/dannyheskett/openbounty) | — | Build hint |
| [Kingdoms of Amalur: Re-Reckoning](https://github.com/Mokomis/open-amalur-android) | — | No signal |
| [Legend of Sword and Fairy, The (a.k.a PAL)](https://github.com/sdlpal/sdlpal) | — | No signal |
| [LEGO Batman: The Videogame](https://github.com/ttom795/LBM_Android) | — | Build hint |
| [LEGO Island](https://github.com/isledecomp/isle-portable) | — | Build hint |
| [LEGO Island](https://github.com/mjkoo/isle-portable) | — | Build hint |
| [Lego Marvel Super Heroes](https://github.com/ttom795/LMS_Android) | — | Build hint |
| [LEGO Rock Raiders](https://github.com/robbert229/lrr-portable) | — | Build hint |
| [LegoLand](https://github.com/facundosterzerforino/legoland-port) | — | Build hint |
| [Little Fighter 2.a](https://github.com/SomeoneIsWorking/lf2-port) | — | Build hint |
| [Look Outsidr](https://github.com/Guixs232/Look-Outside-Recomp) | — | No signal |
| [Machine Party](https://github.com/Deez-coder/machine-party-android-port) | — | No signal |
| [Mafia II](https://github.com/VinTeRuS/mafia2-re) | — | No signal |
| [Magic Carpet 2: The Netherworlds](https://github.com/turican0/MagicBalls) | — | No signal |
| [Mahoyo: Witch on the Holy Night](https://github.com/david419kr/mahoyo-steam-android-port) | — | Build hint |
| [Marble Blast Gold](https://github.com/RandomityGuy/MBHaxe) | — | No signal |
| [Medal of Honour: Allied Assualt](https://github.com/cricastrocoli/openmohaa-android) | — | No signal |
| [Mega Man Maker](https://github.com/JayElDragon/Mega-Maker-Android) | — | No signal |
| [Megabonk](https://github.com/martin2844/OpenBonk) | — | No signal |
| [Megaman Legends](https://github.com/Drakfix/MML_Modernization-Project) | — | Build hint |
| [Metal unit](https://github.com/Juanmote/metal-unit-android) | — | No signal |
| [Mewgenics](https://github.com/zwaetschge/mewgenics-android) | — | No signal |
| [Micropolis](https://github.com/ds17f/andropolis) | — | Build hint |
| [Might and Magic VI, Might and Magic VII, Might and Magic VIII](https://github.com/OpenEnroth/OpenEnroth) | — | Build hint |
| [Mind Maze](https://github.com/rainthefrog/mindmaze-port) | — | Build hint |
| [Minecraft](https://github.com/starling-client/starling) | — | Build hint |
| [Minecraft: Java Edition](https://github.com/GoyDevv/Horizon-Android) | — | Build hint |
| [Minecraft: Java Edition (Ferrite)](https://github.com/razlua/horizon-ios) | — | Build hint |
| [Minecraft: Java Edition (Meridian)](https://github.com/10yukine/meridian) | — | Build hint |
| [MONOMOON](https://github.com/clankerlicious/monomoon-android-unofficial) | — | No signal |
| [Monster Hunter Generations Ultimate](https://github.com/morerokk/MHGURecomp) | — | Build hint |
| [Mount & Blade: Warband](https://github.com/remixer-dec/MNBTool) | — | No signal |
| [Mouse P.I For Hire](https://github.com/cybric7/MouseDroid) | — | No signal |
| [MVP Baseball 2005](https://github.com/alexsharkey32-cyber/mvp2005-recomp-releases) | — | No signal |
| [Nanosaur](https://github.com/firestarter1996/Droidosaur) | — | Build hint |
| [Need for Speed III: Hot Pursuit](https://github.com/ZloiKILLER/nfs3recompiled-android) | — | Build hint |
| [Need for Speed: Carbon](https://github.com/codepdbh/nfscarbonpc-androidevolved) | — | Build hint |
| [Need for Speed: Most Wanted](https://github.com/codepdbh/nfsmw-android) | — | Build hint |
| [Need for Speed: Underground](https://github.com/codepdbh/nfsu1-recompiled) | — | Build hint |
| [Need for Speed: Underground 2](https://github.com/codepdbh/nfsu2-recompiled) | — | Build hint |
| [NetHack](https://github.com/fancypantalons/Amphitere) | — | No signal |
| [No, I'm not a Human](https://github.com/zwaetschge/no-im-not-a-human-android) | — | No signal |
| [Noita](https://github.com/zhouwuqi/noitadroid) | — | No signal |
| [Not a hero](https://github.com/Juanmote/Notahero-Android) | — | No signal |
| [OpenBGI (Buriko General Interpreter engine)](https://github.com/Cytlan/openbgi) | — | Build hint |
| [Operation Carnage](https://github.com/wootbeer/opcarnagedecomp) | — | Build hint |
| [Outlast](https://github.com/PopeyeP1ay/Outlast-Android) | — | No signal |
| [Outlast](https://github.com/VinTeRuS/outlast-re) | — | No signal |
| [Outlast](https://github.com/zwaetschge/outlast-android) | — | No signal |
| [OutRun 2006 Coast 2 Coast](https://github.com/dmillerzx/outrun2-decomp) | — | Build hint |
| [Oxygen Not Included](https://github.com/udarmolota/OxyDroid) | — | No signal |
| [Painkiller Black Edition](https://github.com/phys-winner/pc_decomp_pk) | — | No signal |
| [Passage](https://github.com/judooochp/Passage_Android) | — | Build hint |
| [Penumbra and the Castle of Shadows](https://github.com/IvanCvetanovic/Penumbra-and-the-Castle-of-Shadows-Enhanced) | — | Build hint |
| [Pinball Fantasies](https://github.com/voobrazimoe/pinball-fantasies-native) | — | No signal |
| [Pinball Fantasies](https://github.com/wootbeer/pbfandroid) | — | No signal |
| [Pizza Tower](https://github.com/zwaetschge/pizza-tower-android) | — | No signal |
| [Poke Rogue](https://github.com/PokeRogue-Offline/pokerogue-offline) | — | No signal |
| [Pokeborne](https://github.com/JayElDragon/Pokeborne-Android) | — | No signal |
| [PokéDefense](https://github.com/JayElDragon/pokedefense-android) | — | Incomplete |
| [Pokémon Survivors](https://github.com/JayElDragon/poke-survivor) | — | No signal |
| [Post Void](https://github.com/SanGraphic/PostVoidMobile) | — | No signal |
| [Postal](https://github.com/SDKflux11/Postal1-android) | — | No signal |
| [Prehistorik 2](https://github.com/missingno7/pre2_port) | — | No signal |
| [Prey](https://github.com/phys-winner/pc_decomp_pr_2k17) | — | No signal |
| [Prince of Persia (SDLPoP)](https://github.com/mgrz18/sdlpop-android) | — | No signal |
| [Prince of Persia The Two Thrones](https://github.com/Cleverdee/pop-t2t-android) | — | No signal |
| [Prince of Persia Trilogy](https://github.com/dekamaru/openjade) | — | No signal |
| [Prince of Persia Warrior Within](https://github.com/Cleverdee/pop-ww-android) | — | No signal |
| [Prince of Persia: The Sands of Time](https://github.com/Cleverdee/pop-sot-android) | — | No signal |
| [Prison Architect](https://github.com/udarmolota/pridroid) | — | No signal |
| [Project I.G.I: I'm Going In](https://github.com/rayishere0/Project-IGI-Android-Port) | — | No signal |
| [Project Zomboid](https://github.com/udarmolota/zomdroid) | — | No signal |
| [R.E.P.O.](https://github.com/Zhes-20/R.E.P.O.E.V.R) | — | No signal |
| [Raft](https://github.com/arieco57/raft-recomp) | — | No signal |
| [Ragnarok Battle Offline](https://github.com/nightmoon-kill/RBO-Android-Ports) | — | No signal |
| [Rain World](https://github.com/BelmanteGu/RainWorldAndroid) | — | No signal |
| [RavenField](https://github.com/Sp4wnE/RavenDroid) | — | No signal |
| [Rayman Origins](https://github.com/BelmanteGu/RaymanOriginsPCRecomp) | — | No signal |
| [Resident Evil 1](https://github.com/RE4LeonMeow/ResidentEvil1996Android) | — | Build hint |
| [Resident Evil 2](https://github.com/RetroWave64/re2-recomp) | — | No signal |
| [Resident Evil 2 (2019)](https://github.com/zwaetschge/resident-evil-2-android) | — | No signal |
| [Resident Evil 3: Nemesis](https://github.com/RetroWave64/re3-recomp) | — | No signal |
| [Resident Evil 5: Gold Edition](https://github.com/PedroCavalcanti-coder/RE5-SteamVersion-RecompAndroid) | — | Build hint |
| [Resident Evil 7: Biohazard](https://github.com/XHYN-PH/project-biohazard) | — | No signal |
| [Return to Castle Wolfenstein (3DRTCW)](https://github.com/Noneawe/3DsbsRTCW) | — | No signal |
| [RimWorld](https://github.com/udarmolota/RimDroid) | — | No signal |
| [Rise of the Triad (Rott94)](https://github.com/h4mu/rott94) | — | Build hint |
| [Rollerbot: A Time Journey](https://github.com/sirbilliams/Rollerbot-Android) | — | Build hint |
| [ROTA: Bend Gravity](https://github.com/HarmonyHoney/ROTA) | — | Build hint |
| [Rune Classic](https://github.com/Mokomis/open-rune) | — | Build hint |
| [S.T.A.L.K.E.R.: Shadow of Chernobyl](https://github.com/rolipayr15/OpenXray16-Android-Port) | — | Build hint |
| [Schedule I](https://github.com/zwaetschge/schedule-1-android) | — | No signal |
| [Scorched3D](https://github.com/kinopiowarrior/Scorched3D-Android-Remix) | — | Build hint |
| [Selaco](https://github.com/danillogical/GZSelaco-android) | — | Build hint |
| [Shattered Pixel Dungeon](https://github.com/00-Evan/shattered-pixel-dungeon) | — | No signal |
| [ShortLine](https://github.com/konovalov-aleks/reSL) | — | Build hint |
| [shovel knight treasure trove](https://github.com/BelmanteGu/ShovelKnight-PC) | — | No signal |
| [Silent Hill 3](https://github.com/heathercherymason-beep/SH3AndroidEvolved) | — | No signal |
| [Singularity](https://github.com/cosmo-jar/Singularity-recompiled) | — | No signal |
| [Skipper and Skeeto in Pretpark](https://github.com/jjmhalew/SkipperRE) | — | No signal |
| [SkyRoads](https://github.com/cpinan/godot-skyroads) | — | No signal |
| [Slay the Spire](https://github.com/ModinMobileSTS/SlayTheAmethystModded) | — | No signal |
| [Slay the Spire 2](https://github.com/ModinMobileSTS/Sts2MobileLauncher) | — | No signal |
| [Songs of Syx](https://github.com/shagaabi/SyxDroid) | — | No signal |
| [Sonic 3 & Knuckles](https://github.com/Eukaryot/sonic3air) | — | No signal |
| [Sonic Adventure 2](https://github.com/kittycache9/OpenSA2) | — | No signal |
| [Sonic CD](https://github.com/RSDKModding/RSDKv3-Decompilation) | — | Build hint |
| [Sonic Classics](https://github.com/awkto/sonic123-mobile) | — | No signal |
| [Sonic Nexus (2008 demo)](https://github.com/Moonfire2560/RSDKv2-Decompilation-OUYA) | — | Build hint |
| [Sonic R](https://github.com/ZinexDa/sonic-r-android) | — | No signal |
| [Sonic Robo Blast 2](https://github.com/bitten2up/SRB2-Android) | — | Build hint |
| [Sonic the Hedgehog](https://github.com/RSDKModding/RSDKv4-Decompilation) | — | Build hint |
| [Space Rangers HD: A War Apart](https://github.com/pakompom/SpaceRangersHD_FPC) | — | No signal |
| [Space Station 14](https://github.com/SolomonNumb1/space-station-14-mobile) | — | No signal |
| [Spelunky Classic (Spelunky PSP)](https://github.com/dbeef/spelunky-psp) | — | Build hint |
| [Spider-Man 2](https://github.com/Player124413/spider-man-2-pc-edition-recomp) | — | Build hint |
| [Spongebob Employee of The Month](https://github.com/sirbilliams/SpongebobEOTM-Android) | — | No signal |
| [Spore](https://github.com/VinTeRuS/spore-re) | — | No signal |
| [Star Trek: Elite Force II](https://github.com/imjustadudegamer/Provenance-Elite-Force-II-decomp-Android-linux) | — | No signal |
| [Star Trek: Klingon Honor Guard](https://github.com/imjustadudegamer/Klingon-Honor-GUARD-Android-Linux) | — | No signal |
| [Star Trek: Voyager - Elite Force](https://github.com/imjustadudegamer/VoyagerSP-Android) | — | No signal |
| [Star Wars: Battlefront](https://github.com/KameradIngvarr/battlefront-android-eternal) | — | No signal |
| [Star Wars: Empire at War](https://github.com/Glenn332/Empire-At-War-Browser-Edition) | — | No signal |
| [Starbound](https://github.com/RohanBhattacharyya/oSBM) | — | No signal |
| [StarCraft + Broodwars](https://github.com/kinopiowarrior/StarDroid) | — | No signal |
| [Stardew Valley](https://github.com/Ekyso/Cinderbox) | — | No signal |
| [Street Legal Racing: Redline](https://github.com/nedobylskiy/SLRR_rev) | — | No signal |
| [Streets of Rage Remake](https://github.com/Juanmote/sorr-android) | — | No signal |
| [Stronghold Crusaders Stronghold Crusader HD / Extreme HD](https://github.com/phys-winner/pc_decomp_strhld) | — | No signal |
| [Supaplex](https://github.com/SlopPort/supaplex-android) | — | Build hint |
| [Super Mario War](https://github.com/doctormajid7-ux/supermariowar-android-2Pdualscreen) | — | Build hint |
| [Super Star Trek Meets 25th Anniversary](https://github.com/JeodC/SuperStarTrek25thGMS) | — | No signal |
| [SUPERHOT](https://github.com/zwaetschge/superhot-android) | — | No signal |
| [Sword Heroes' Fate](https://github.com/Upwinded/JXQY-all-in-one) | — | Build hint |
| [System Shock](https://github.com/raposomiguel50/system-shock-android) | — | No signal |
| [Tails Adventure](https://github.com/mechakotik/tails-adventure) | — | Build hint |
| [Team Fortress Classic (TF15-Client)](https://github.com/Velaron/tf15-client) | — | Build hint |
| [Techmino](https://github.com/26F-Studio/Techmino) | — | No signal |
| [Terraria](https://github.com/FireworkSky/tML-Pocket-Launcher) | — | No signal |
| [The Binding of Isaac](https://github.com/whylurking/IsaacRecomp) | — | Build hint |
| [The Cabin Factory](https://github.com/zwaetschge/the-cabin-factory-android) | — | No signal |
| [The Elder Scrolls III: Morrowind (OpenMW for Android)](https://github.com/xyzz/openmw-android) | — | No signal |
| [The Elder Scrolls IV: Oblivion](https://github.com/ttom795/Oblivion_Android) | — | Build hint |
| [The Forest](https://github.com/XHYN-PH/project-peninsula) | — | No signal |
| [The Jolly Gang's Misadventures in Africa](https://github.com/base64E/The-Jolly-Gang-s-Misadventures-in-Africa-Android-port) | — | No signal |
| [The Settlers](https://github.com/Pyrdacor/freeserf.net) | — | No signal |
| [The Settlers II: Gold Edition](https://github.com/fthomys/ReSettlered2) | — | Build hint |
| [The Settlers III](https://github.com/dos-ise/settlers-remake) | — | No signal |
| [The Settlers III (JSettlers)](https://github.com/paulwedeck/settlers-remake) | — | No signal |
| [The Simpsons: Hit & Run](https://github.com/Carlox33/The-Simpsons-Hit-and-Run-Android) | — | Build hint |
| [The Sims 2](https://github.com/phys-winner/pc_decomp_ts2) | — | No signal |
| [The Sims: Legacy Collection](https://github.com/zwaetschge/sims-legacy-android) | — | No signal |
| [The Ur-Quan Masters](https://github.com/JHGuitarFreak/UQM-MegaMod-Archived) | — | No signal |
| [The Void/Tension](https://github.com/phys-winner/pc_decomp_void) | — | No signal |
| [Theme Hospital](https://github.com/alanwoolley/CorsixTH-Android) | — | No signal |
| [Theme Hospital](https://github.com/mrmushrooms11/themehospitalthor) | — | No signal |
| [Therapy with Dr Albert Kruger](https://github.com/Unkzittys/TherapyWithDrAlbertKrueger_AndroidPort) | — | No signal |
| [Thief: The Dark Project](https://github.com/inkmaker-droid/darkengine) | — | Build hint |
| [Time Gate: Knight's Chase](https://github.com/nayo186/TimeGateClassicReborn) | — | No signal |
| [Tomb Raider I-III Remastered Collection](https://github.com/NiceKaleido/Thor-Raider-1-3) | — | No signal |
| [Torchlight](https://github.com/GreenSwampDweller/torchlight-rekindled) | — | Build hint |
| [Touhou Koumakyou ~ the Embodiment of Scarlet Devil (netplay)](https://github.com/cardanawandra/th06) | — | No signal |
| [Trackmania Turbo](https://github.com/zwaetschge/trackmania-turbo-android) | — | No signal |
| [Transformers: The Game](https://github.com/sindufha/transformers-the-game-recomp) | — | No signal |
| [Tristan](https://github.com/ewing002/tristan-port) | — | Build hint |
| [Tōhō 6: The Embodiment of Scarlet Devil](https://github.com/CNTianQi233/th06-sdl2) | — | Build hint |
| [Tōhō 8: Imperishable Night](https://github.com/kauri-off/th08-rs) | — | Build hint |
| [Ultima Online](https://github.com/MobileUO/MobileUO) | — | No signal |
| [Ultima V: Warriors of Destiny](https://github.com/synthwave-pixel/ultima5) | — | No signal |
| [Ultima VII](https://github.com/exult/exult) | — | Build hint |
| [Ultimate Spider-Man (2005)](https://github.com/deivid22srk/Ultimate_Spider_Man_Android) | — | Build hint |
| [Ultra Street Fighter IV](https://github.com/BelmanteGu/UltraStreetFighterIVPCRecomp) | — | No signal |
| [Unciv](https://github.com/yairm210/Unciv) | — | No signal |
| [UnNetHack](https://github.com/gurrhack/UnNetHack-Android) | — | Build hint |
| [Unreal](https://github.com/Andiweli/Unreal-Android) | — | No signal |
| [Unreal Tournament](https://github.com/Andiweli/UT99-Android) | — | No signal |
| [Unreal Tournament 3](https://github.com/phys-winner/pc_decomp_ut3) | — | No signal |
| [Urban Assault](https://github.com/eightiesjapan/DroidUA) | — | No signal |
| [Vakantie racer](https://github.com/larsvanbuuren/vakantieracer-android) | — | No signal |
| [Valheim](https://github.com/udarmolota/ValDroid) | — | No signal |
| [WACCA Reverse](https://github.com/Decycle/Lily) | — | Build hint |
| [Wacki: Kosmiczna rozgrywka](https://github.com/mszula/wacki) | — | Build hint |
| [Warcraft 3](https://github.com/nikoltu/W3AndroidEngine) | — | No signal |
| [Warcraft II: Battle.net Edition (with Beyond the Dark Portal)](https://github.com/nlwstein/tidewater) | — | Build hint |
| [Warcraft II: Remastered](https://github.com/nikoltu/WargusHD-android) | — | Build hint |
| [Warcraft II: Tides of Darkness](https://github.com/blairisme/warcraft) | — | No signal |
| [Warning Forever Plus](https://github.com/okeBUDDY/wf-plus) | — | Build hint |
| [Watch_Dogs](https://github.com/zwaetschge/watch-dogs-android) | — | No signal |
| [White Album 2](https://github.com/dorakyuraduang/whitealbum2-Android) | — | No signal |
| [White Album 2](https://github.com/codescv/wa2port) | — | No signal |
| [WHITE ALBUM 2](https://github.com/arewhyand/white-album-2-mobile-port) | — | No signal |
| [Wildermyth](https://github.com/hung-eggie-do-covergo/wildermyth-android) | — | No signal |
| [Wolfenstein](https://github.com/CheffCorleOne/wolf2009-sp) | — | No signal |
| [Wolfenstein 3D](https://github.com/CanavarIT/WOlfhound3D) | — | No signal |
| [Wolfenstein RPG](https://github.com/sandstranger/com.mobilerpgpack.phone) | — | Build hint |
| [Wonderful Everyday/Subarashiki Hibi](https://github.com/nurwed/openbgi-subahibi-android) | — | Build hint |
| [Woody Woodpecker: Escape from Buzz Buzzard Park](https://github.com/jjmhalew/WoodyRE) | — | No signal |
| [World of Warcraft Forever](https://github.com/Jreese702/DS-Forever) | — | No signal |
| [X-men Legends II: Rise of Apocalypse](https://github.com/SomeoneIsWorking/xmen2) | — | Build hint |
| [XIII](https://github.com/sawtoothcurtis/OpenXIII) | — | Build hint |
| [Yu-Gi-Oh! Power of Chaos](https://github.com/Johanfer12/Yu-Gi-Oh-Power-of-Chaos-Remake) | — | No signal |
| [YU-NO: A Girl Who Chants Love at the Bound of this World](https://github.com/fiksr/yuno-android) | — | No signal |
| [Zelda: Dungeons of Infinity and Beyond](https://github.com/JayElDragon/Zelda-Dungeons-Of-Infinity-Android) | — | No signal |
| [Zeliard](https://github.com/awkto/zeliard-decomp) | — | No signal |
| [Zeus: Master of Olympus](https://github.com/mosestyle/ZeusDroid) | — | No signal |
| [Zuma Deluxe](https://github.com/astola-studio/ZumaDeluxeAndroid) | — | No signal |
| [ZZT](https://github.com/kerryhigh/zzt-android) | — | No signal |
