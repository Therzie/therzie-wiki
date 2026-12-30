---
title: Monstrum 2.0 Early Access changelog
description: Every Monstrum 2.0 Early Access patch, newest first.
---

Every Monstrum 2.0 Early Access patch, newest first. The same text ships as CHANGELOG.md with the mod.

:::note
Since 1.7.0 your Therzie.Monstrum.cfg is reorganised on the first start: settings you changed are kept, there is no need to delete it anymore.
:::

## 2.0.0

**Early Access patch 1.06**

* Requires TherzieLibrary 1.0.5
* Added Runehorn, The Storm Unchained: new Mountain boss with his own altar, vegvisir and trophy
* Added Stormdrinker, the lance of Runehorn
* Added a title under the names of Asmodeus, Svält and Vrykolathas
* Changed the boss weapon upgrades: quality 3 and 4 now ask for the trophy of their boss

**Early Access patch 1.05**

* Fixed missing Obsidian Golem throw and block sounds
* Fixed Hel's Wraith and other creatures dropping items without their sparkle
* Asmodeus is heavier and harder to push around

**Early Access patch 1.04**

* Requires TherzieLibrary 1.0.4
* Fixed Monstrum creatures sliding around on ice
* The Frozen Greydwarf Shaman now follows the Remove frozen greydwarves setting
* Fixed trophies sharing a place on the trophy screen
* Fixed dismounting when typing in chat, and chairs and ships not working after dying in the saddle
* Fixed the Vegvisirs to Vrykolathas and Svalt not finding a place in new worlds
* Fixed missing models, sounds and effects (stone golems, serpents and more)
* Fixed Ancient Shaman drops
* Fixed errors from the Snarler and Damned Soul
* Thanks to the community for a detailed bug report

**Early Access patch 1.03**

* Requires TherzieLibrary 1.0.3
* Fixed the Svalt temple making a burial chamber in the next zone flicker dark

**Early Access patch 1.02**

* Requires TherzieLibrary 1.0.1.
* Frostmaw also spawns in the sea south of the Deep North.
* Razorback and Duskclaw hit harder.
* Wild cubs no longer get attacked by their own kind.
* Svalt pit: no more standing on the offering bowl; the fire wall burns you.
* Thornbloom keeps spawning with Expand World Data.
* Less lag.

**Early Access patch 1.01**

* Snowmauler: petting a tamed one shows hearts again instead of pink squares.

**Requirements**

* Requires TherzieLibrary. It holds the shared materials and gems, the scythe kit and the weapon animation sets.
* Warfare is now optional. Without Warfare the Blood Thirster still works as a full scythe, the Frozen Magus keeps its rune and the Frozen Ranger keeps its own bending bone bow. With Warfare installed, its Rune Forge and gem extras also apply to the mini-boss weapons.
* Requires BepInExPack 5.4.2360.
* Includes every change of Monstrum 1.7.0.
* Black Forest bears: Duskclaw (the Black Bear) spawns next to the vanilla Bear and now follows the Black Bear config. Each can be turned off (Black Bear: Enable Black Bear, Enable vanilla Bear). With only the Black Bear on, it drops 4-5 pelts and a Bear paw, and every recipe and build piece that asks for the vanilla bear trophy or hide asks for the Black Bear trophy and pelt; with only the vanilla Bear on, it switches the other way.
* The Obsidian Golem trophy drops 25 % of the time again (was 100 %).
* Mistskitter: drops Skitter Silk and a new Mistskitter Trophy. Thornbloom: drops Thornbloom Sap and a new Thornbloom Trophy. A Mistskitter that blows itself up still drops its silk.

**Remade creatures**

* The remade creatures keep their prefab names, so existing worlds, tamed creatures and items keep working.
* Snarler: new model, 15 % bigger, 60 health. Its bites land better, it watches its target, growls only at players, crouches before it jumps and flees at 15 % health. It hunts boars and deer now and then and gets more aggressive with each star.
* Duskclaw (the Black Bear): new model with layered fur. It is back in the Black Forest by default with 200 health, and now and then hunts deer and Razorbacks.
* Ridgebreaker (the Grizzly Bear): new model with layered fur, 640 health and a new ground slam where it smashes both paws into the ground. 3 seconds between attacks.
* Razorback: new model and 200 health.
* Prowler: new sabre tooth look and a new Prowler Fang model.
* Rotting Elk: new model, a charging horn sweep, its own ragdoll and trophy with the new head, and no more idle fidgets once it has spotted you.
* Obsidian Golem: new model and four new attacks: a sweep of obsidian splinters, a cone of knapped glass flakes, a field of breakable glass spikes, and below 50 % health it sinks into a glowing rock pile that blows apart. The ground spikes no longer push players around or trap them.
* Bloodgill: new model. It circles you once with its fin out, then dives and breaches up against your boat. It breaks off when you are too fast, on land, or when it gets hurt.
* Snowmauler: faster standing bite, and its two-legged maul stops after the first claw when nobody is in reach.
* Frozen Soul: no more pulsing nova on its ground slam.
* Frozen Souls drop 1 to 2 Frozen Bones, a new material for Warfare's Nord weapons.
* Star colours for 1 and 2 star creatures.

**New creatures**

* Thornbloom (Mistlands): a plant creature that sleeps in open ground and next to Yggdrasil roots and crawls out toward you when you come close. It lobs a nectar mortar that slows you, erupts roots from the ground with a head slam, and grows stronger with each star.
* Mistskitter (Mistlands): spider egg sacs near guard towers and ruins, in infested mines and in rare nests. Walk up close and a Mistskitter leaps out of the sac at your face, bites once and hops back. A dodge roll or running off makes it miss. Broken sacs can drop a Mistskitter Egg, and a sac grows back one in-game day after it is gone.
* Frostmaw Serpent (Deep North): a frost sea serpent with a frost breath, a dive and an underwater strike, and a ram on boats. Drops Frostmaw Scale, Frostmaw Meat and the Frostmaw Serpent Trophy. Cooked Frostmaw Meat: 95 health, 32 stamina, 6 regen, 25 minutes. With Warfare, Frostmaw Scales and the trophy are used to upgrade the Nord Trident and Nord Javelin.
* The Frostmaw Serpent now spawns in the open sea off the Deep North: at most 1 at a time, 5 % chance every 1000 seconds, day and night. Both are in the config under "3 - Creatures | 9 Deep North | Frostmaw (FrostmawSerpent_TW)".

**Mini-bosses**

* Asmodeus: new horned giant adder model in a rebuilt arena (AltarAsmodeus_TW) with Plague colours. Two phases: at 50 % health he enrages and adds his burrow and venom fan. New tail slap that throws you, venom pools that poison through armor, and slam, dive and burrow turn to you until they hit. The arena is 20 % bigger and he stays inside it. 800 health (was 1200).
* Svalt: new, more demonic look and a new altar (AltarSvalt_TW) with a blood-sealed door and Blood Ritual guardians (Shaman and Brute). Phase messages at 67 % and 33 %, the boss music starts right away, his four-legged bite is 20 % faster, and Burning Hunger spawns beside him with 25 % less health. 2200 health (was 2500).
* New look for the Vegvisirs of Asmodeus, Svalt and Vrykolathas: every stone has its own glowing carving with a rune band and is dressed in the theme of its boss. Their fire bowls give light again.
* Vrykolathas: new model in a new graveyard arena with a Hel statue (AltarVrykolathas_TW replaces the old altar). Three phases at 66 % and 33 %, new attacks Grave Hands, Soul Chain and Corpse Rain, and Raise the Dead brings Draugr out of the graves (at most 3 alive). Below 33 % a blood phase: blood red look and weather, 25 % lifesteal, his bolts leave blood pools where you take 30 % more damage from him, and an aggressive slap. The arena wraith spawners spawn vanilla Wraiths. 4500 health (was 5000).

**Mounts and taming**

* Every bear has its own saddle with a recipe from its biome: Duskclaw Saddle (Black Forest), Ridgebreaker Saddle (Mountains) and Snowmauler Saddle (Deep North). Saddles are double sided now.
* Wild cubs: after Eikthyr is defeated, a cub can come along with a wild Snarler, Duskclaw, Ridgebreaker, Prowler, Snowmauler or Razorback. Lure it with a Cub Treat (cauldron: 2 Raw Meat and 1 Honey), tame it in a pen, and it grows up only once tamed.
* Remade cubs for Snarler, Duskclaw, Ridgebreaker, Prowler and Snowmauler, and a remade Razorback Piglet.

**Food**

* Spider Omelette: cook 1 Mistskitter Egg with 2 Jotun Puffs in the cauldron for 5 omelettes.
* Mistlands Mount Treat (cauldron: Mistskitter Egg, Purified Swamp Meat and 2 Sap, makes 4): feed it to your mount while riding to restore 40 % of its stamina over 15 seconds.
* Lox Bone Broth, Plains (cauldron level 3: 2 Lox Bone, 1 Barley Flour and 2 Cloudberries, makes 2): 30 health, 80 stamina, 3 regen, 30 minutes.
* Charred Shark Skewer, Ashlands (cauldron level 5: 1 Shark Meat, 1 Asksvin Meat and 2 Fiddlehead, makes 2): 105 health, 35 stamina, 6 regen, 30 minutes.
* Monstrum's dishes can be placed on the table with the vanilla Serving Tray, like every vanilla dish.
* Cooked Bloodgill Meat: 23 health and 70 stamina (was 40 / 74), the reverse of Cooked Serpent Meat.
* Frostmaw Stew, Deep North (cauldron level 7: 1 Frostmaw Meat, 2 Kale and 2 Lingonberries, makes 2): 115 health, 38 stamina, 7 regen, 30 minutes.

**Trophies**

* Updated trophies for Snarler, Duskclaw, Ridgebreaker and Rotting Elk to match the new models.
* New trophies for the Prowler, Razorback, Frostmaw Serpent, Snowmauler, Svalt and Vrykolathas to match the new models.
* Trophies hang centred and flat on item stands, at the same size as on the ground (the Obsidian Golem trophy was too large on a stand).

**Removed**

* Rugs are not in 2.0 while they are being redesigned for the new models.

## 1.7.0

* Requires Warfare 2.0.0.
* Requires TherzieLibrary 1.0.0.
* New Swamp creature: the Rotmaw, an undead crocodile that replaces the Crawler. It hunts in and around the swamp water (rarely by day, more often at night, with stars only at night), bites, snaps to the side, lunges out of the water, and turns round to smash its tail on players who flank it or climb onto its back. Drops Rotten Pelt, Guck, Withered Bone and the Rotmaw Trophy. The Crawler, its trophy and its config section are removed: Crawlers and Crawler Trophies in existing worlds and inventories disappear.
* Translations for 12 languages (Chinese, French, German, Italian, Korean, Polish, Portuguese Brazilian/European, Russian, Spanish, Thai, Ukrainian) in config/TherzieTranslations/Monstrum. Texts that did not change keep the community translation, the rest is machine translated: corrections are welcome.
* New translations: Japanese, Traditional Chinese and Turkish (AI translated, using the official Valheim terms; corrections are welcome on the Therzie Discord).
* European Portuguese translated again from the English: it was mostly a copy of the Brazilian text.
* New config options per creature: Enable <creature> and Spawn chance (day/night where it has two spawns) for Fox, Razorback, Rotting Elk, Rotmaw, Obsidian Golem, Grizzly Bear, Prowler and Bloodgill (day/night), and Taming time and Fed duration for every tameable creature (Fox, Razorback, Black Bear, Grizzly Bear, Prowler, Snowmauler). Defaults are the previous values, except the Bloodgill (see below).
* Deep North creatures moved here from Warfare: Frozen Souls (Deep North skeletons with warrior, ranger and magus loadouts, Frozen Soul Trophy), the Snowmauler (rideable Deep North bear with saddle, pelt and trophy), the Hexen behaviour fix and the Deep North spawn changes. Prefab names stay the same, so existing worlds and items keep working. Their settings are now in Therzie.Monstrum.cfg (defaults on the first start).
* Svalt and Vrykolathas have their own boss fight music.
* Svalt fight reworked: the fight now builds up in three phases. Above 67 % health he only bites, slaps and gores with his antlers, with more room between attacks; at 67 % he roars and adds his bite grab and the Burning Hunger summon; below 33 % (was 35 %) he enters Blood Frenzy with the Leap Slam. His attack tempo and run speed rise with each phase (up to 7.5, with quicker acceleration and turning and a faster run animation). Svalt is now a fire beast. His hind legs, tail and antlers burn permanently and his footprints set the ground on fire, which also lights up the dark temple. The poison drip is gone and his kit is slash and fire only (no more poison damage); his slow is now Crippling Bite. His summon glows like fire instead of green, and his taunt roar flickers the room blood red and shakes the camera.
* Blood in the Svalt temple during the fight: blood drips from the ceiling, pools grow as Svalt loses health and a blood wave bursts out at his Blood Frenzy.
* Burning Hunger skeletons look like walking torches: charred, glowing bones, flames all over the body and a light around them. Their fireball is a burning, tumbling skull with a lava trail.
* The Svalt Trophy has burning antlers, also on item stands.
* Svalt temple door reworked: it is closed only while Svalt is alive in the arena and a living player is inside; after a wipe it opens right away (no more waiting or relogging). Svalt keeps his remaining health.
* Mini-boss weapons are now part of Monstrum: Viper Fangs (Asmodeus), Hellblade Cleavers (Svalt) and Blood Thirster (Vrykolathas). Blood Drinker (ScytheVampiric) is retired.
* Mini-boss weapons can be upgraded and repaired (Viper Fangs at the Workbench, Hellblade Cleavers and Blood Thirster at the Forge), with materials of their biome, a Monstrum trophy at level 3 and the boss trophy at level 4, and beyond level 4 at the Forge of Potentials. They still only drop from their boss; config option Boss weapons craftable (default off) makes them craftable too.
* Blood Thirster: lifesteal (10 % of the damage dealt, at most 5 % of your health per hit, configurable), blood red glow, and a new secondary attack: a bloody 360 spin that pulls enemies towards you instead of pushing them away. It no longer deals more damage at low health.
* Fixed missing materials and pink effects: Burning Hunger fire hands and spawn effects, Vrykolathas ice explosion, monster hit/death/slam effects, the Shark and the bear saddle.
* Fire effects now use Valheim's own fire: Svalt's burning hands and summon, the Burning Hunger fireball, impact, burning ground, fire nova, summon and death.
* Boss altars, vegvisirs and the Svalt temple use Valheim's own fire (braziers, green flames, the temple door fire wall); the Asmodeus altar has a proper poison vapour instead of white squares.
* Native Linux (Vulkan) support: monsters, effects and materials no longer turn pink.
* Bloodgill spawns reworked: it now appears in open sea only, where the seabed is at least 5 m deep (no more Bloodgills stuck in the surf or on beaches), and is found a lot more often: every 1000 seconds a 3 % chance by day and 6 % by night (was 1 % every 2000 seconds).
* Serpent rework (vanilla Serpent): it now rams the boat when its target is aboard, damaging the ship and the players on it and rocking the boat, engages faster, gives up on targets beyond 80 m and no longer gets stuck on boats. One config switch: Serpent rework (default on).
* Serpent ram against fast ships: the Serpent now keeps pace with a sailing ship during its ram, so the ram also lands when you sail at full speed. A Serpent that falls behind a fast ship keeps chasing instead of turning away and starting over.
* Serpent spawns: Serpents now also appear by day in clear weather (vanilla only spawns them at night or in rain and storms). New config section Serpent with Spawn chance (night) 5 %, Spawn chance (day) 1.5 % and Spawn chance (rain and storm) 8 % (vanilla 5 / 0 / 5). On a server with Lock Configuration on, the server's values are used.
* Riding Monstrum mounts: Jump no longer throws you off. Dismount with Crouch + Jump (Left Ctrl + Space, gamepad: alt key + Jump) or with Use as before. A key hint bar shows the mount's attacks and controls while you ride, and mount attacks now follow your own Attack, Block and Secondary attack key bindings (gamepad works too).
* Smoother riding camera: less bobbing from the mount's gait and the horizon stays level.
* Snowmauler saddle redesigned: a narrow riding saddle that fits the rider instead of the wide box, with a rein bar you hold, a bridle and reins, and one wide cinch round the belly. The saddle item on the ground has the new look too.
* Snowmauler while ridden: the run no longer judders, it only uses its four-legged attacks (bite, maul and charge; no more standing up on two legs with you on its back), and those come 25 % faster. Wild Snowmaulers are unchanged.
* Performance: less work every frame and nothing piles up anymore when you log out and back in. Weapon effects of Viper Fangs, Hellblade Cleavers and Blood Thirster, Deep North skeletons, cooking station, oven and fermenter recipes, ballista targets and config handlers no longer stack per world load, and changing a Monstrum creature's taming option no longer affects vanilla creatures.
* Config file reorganised into drawers per type and biome, for example "3 - Creatures | 1 Meadows | Snarler (Fox_TW)", "4 - Bosses | 2 Black Forest | Svalt (BossSvalt_TW)" and "6 - Items | Food | Bear Jerky", with the prefab name behind every creature. Settings you changed move along automatically, untouched settings follow the new defaults and old sections are cleaned up.
* The Fox is now called Snarler.
* With Warfare installed, Warfare's "Boss weapons craftable" option decides for the Monstrum mini-boss weapons too.
* New Swamp food: Rotting Elks and Rotmaws drop Rotten Meat (eating it makes you puke); it replaces Rotten Elk Meat, which is removed. Purify it in the cauldron (2 Rotten Meat + Thistle) into Purified Swamp Meat and cook that with a Turnip into 2 Swamp Mount Treats. Feed a treat to your mount while riding: it restores 20 % of its stamina over 15 seconds (3 minute cooldown).
* Rotmaw: no longer weak to fire and blunt, and it now staggers for about 2.25 seconds like vanilla creatures (was about 1 second).
* Bear meat: the Mixed Grill now uses Bjorn Meat instead of Bear Steak. Bear Steak only drops from the Grizzly Bear in the Mountains, and Cooked Bear Steak is now Mountain food: 47 health, 16 stamina, 3 regen, 25 minutes. The Black Bear drops Bjorn Meat.
* Fixed: mounting a Razorback, bear, Prowler or Snowmauler no longer throws you off right away (it happened about half the time).
* The Swamp Mount Treat has its new icon.
* Ashlands: Morgen in Putrid Holes respawn now, 30 minutes after they are killed (one in-game day). Config `Ashlands / Putrid Hole Morgen respawn (minutes)`, 0 = vanilla (never). A workbench in the hole still stops the respawn.
* Ashlands: Morgen in the open world spawn more often (15 % chance every 1500 s, vanilla 5 % every 4000 s) and can have up to 2 stars. Config `Ashlands / World Morgen spawn chance` and `World Morgen spawn interval (seconds)`.
* Ashlands: up to 2 Fallen Valkyries at the same time (vanilla 1).
* New config per tameable creature: `Tamed sound volume` (Normal, Damp25, Damp50, Damp75 or Off), only on your own client; cubs follow their adult. Tamed creatures and cubs make their idle sound at most once every 120 s.
* The hip holster and the weapon animations now come from TherzieLibrary. Monstrum's own copy is removed, so there is no second hip holster anymore.

## 1.6.1

* Removed unnecessary log spam from server installs
* Patched to fix audio effect issue with StartupAccelerator installed
* Fixed creature spawns to work with latest Valheim spawn system changes
* Fixed capes clipping through character

## 1.6.0

* Updated for Valheim 1.0
* Removed Black Bear because of conflict with Bjorn, replaced Black Bear recipes with Bjorn drops

## 1.5.1

* Updated ServerSync for Valheim update

## 1.5.0

* Updated LocationManager to fix Jotunn location error
* Mixed Grill now crafts from 1x to 3x due to the grindy recipe
* Added Ukrainian localization

## 1.4.9

* Nerfed Bloodgill shark spawn rate
* Increased drops from Bloodgill shark
* Fixed hit colliders for Bloodgill shark
* Changed and added some old effects
* Fixed Vulkan and Mac shader issues

## 1.4.8

* Upload fix for corrupted previous Upload
* Fix for Monstrum locations, they should now clear debris properly on generation
* Fixed Svalt temple environment and lightning
* Fixed collider on Svalt braziers that could get you stuck
* Fixed Rotten rug collider 

## 1.4.7

* Updated LocationManager
* Added Blood Thirster dual scythe weapons to Vrykolathas drop table
* Updated Russian translations

## 1.4.6

* Fix for broken shaders
* Updated translations for Russian

## 1.4.5

* Update fix for PieceManager

## 1.4.4

* Update fix for Bog Witch Valheim update
* Fixed a bug that prevented you from dismounting and removing saddle from Monstrum tameables
* Monstrum mounts now use stamina when attacking
* Separated translation localizations built within the mod into a separate folder "TherzieTranslations" that goes in your config folder 

## 1.4.3

Small hotfix patch!

* Fixed loading times for Linux servers
* Buffed shark meat and sharkfin soup values
* Nerfed shark spawn rate

## 1.4.2

* Bloodgill sharks can no longer hit you directly while chewing the boat
* Bloodgill sharks health nerfed slightly
* Bloodgill sharks are now weak to lightning
* Removed GlobalKey for Bloodgill shark spawning
* Updated PieceManager for improved loading time
* Cooked shark meat now also gives +25 swim skill

## 1.4.1

* Nerfed Shark health and damage
* Increased time in between attacks
* Lowered Shark spawn rate
* Fixed Grizzly bear claw attack animation loop
* Mixed grill food now uses fox, bear and wolf meat as ingredients

## 1.4.0

* Fixed Svalt spawning on top of his dungeon
* Fixed values for Shark meat + shark fin soup
* Re-added OpenGL and Vulkan support

## 1.3.9

* You can now use mount attacks when using Monstrum mounts, thank you Azu!
* Added charge attack to Black and Grizzly bears
* Bloodgills sharks have been nerfed and changed from the Ashlands to the Ocean biomes and will spawn between 3500-7500 meters distance from world center
* Bloodgill food recipes have been nerfed to lower level

## 1.3.8

* Fix for LocationManager offeringbowl errors, thanks Jere and Blacks7ar for the fix!
* Reduced Asmodeus altar generation from 15 to 10

## 1.3.7

* Fixed final remaining znetview location errors

## 1.3.6

* Update for latest Valheim patch
* Lowered Svalt door timer from 10 mins to 8 mins

## 1.3.5

* Added a fancy new Changelog
* Fixed errors for bear cubs
* Fixed Vrykolathas altar generation for Swamp
* Changed Fox jerky to now require 1 meat instead of 2
* Slightly buffed drop chances for all monsters in Monstrum
* Updated German translations

## V1.3.4

* Black bears and Grizzlies now roar less frequently and with a lower volume
* Fixed some broken FX effects
* Force has been added to location generation for Monstrum locations

## V1.3.3

* Rewrote all spawners, balanced them out and added day and night spawners with different values and star chances -> Big shoutout to my man Shark!
* Increased Obsidian amount dropped by Obsidian golems
* Fixed swim animation for Crawlers
* Overhauled Prowler animations and attacks, nerfed health
* Updated Chinese and Polish translations
* Increased height delta for Vrykolathas altar slightly

## V1.3.2

* Overhauled Crawler hitbox colliders
* Fixed IK movement for Bears, Razorbacks, Prowlers
* Fixed blood being too bright

## V1.3.1

* Added OpenGL support for all my mods
* Decreased Prowler alert range for better taming experience
* Increased consume range for Grizzlies
* Added eye color to rugs

## V1.3.0

Be sure to delete your old Monstrum config for this update!

* Updated Polish translations
* Added new leather and tusk drops for Razorbacks for crafting the new Razorback armor set from my Armory mod patch 1.1.3
 

## V1.2.9

At least it ain't missing localizations this time :D sorry folks!

* Fixed location generation causing worlds to bugout with UpgradeWorld command

FYI: You don't need to rerun any of the Monstrum commands if you already have the locations added to your world.

## V1.2.8

* Final-final fix for the last missing localization files.. pinky promise!

## V1.2.7

* Final fix for last missing localization files

## V1.2.6

* Added new effects for all Monstrum mods
* Fixed a bug that caused Asmodeus boss event music to go on endlessly after killing
* Fixed rotten rug collider bug that caused it impossible to target with hammer
* Reduced dust cloud footstep particle size for monsters

Updates with more translations and fixes will follow up soon!

## V1.2.5

* Fixed Monstrum rug hammer category

## V1.2.4

* Updated dependencies for Valheim update
* Overhauled some old particle effects
* Removed pickaxe damage from Ancient shaman at Svalt altar
* Fixed LOD bug with Prowler cubs
* Fixed spawners for Crawler and Prowlers
* Moved all Warfare and Monstrum pieces to the new hammer category tab "Warfare"

## V1.2.3

* Fix for Valheim update
* Removed Keymanager completely, it's served it's purpose for me and it does more harm than good at the moment, this will allow players to use my mods offline and probably solve connection issues for some
* Fixed Rotting elk not being able to swim properly
* Rebalanced mount stamina values scaling
* Buffed Asmodeus poison damage and his poison spit will now slow your movement speed

## V1.2.2

* Lowered Fox sound volume
* Moved food for Ashlands/DeepNorth to the split off mods
* Fixed some missing effects

## V1.2.1

* Last fix for Svalt's boss door, promise :')

## V1.2.0

* Re-added and fixed Svalt's door!

## V1.1.9

* Removed Svalt firewall bug that blocked entry on servers
* Fixed some translations

## V1.1.8

Big changes as Monstrum has been split into three mods for easier maintenance and giving players more freedom of choice on end game extension
Monstrum will now be split into content up till Mistlands, Ashlands and Deep North content

* Rebuild the entire project and fixed a lot of unnoticed errors
* Temp. disabled Svalt's boss door till fix is ready
* Moved all rug build pieces from Warfare to Monstrum
* Added Mammoth and Ashen fur rugs
* Moved the Lightning resistance mead from Monstrum to Warfare
* All monsters now correctly drop loot after the corpse removal effect
* Replaced Razorback with a new model for better animations and boar riding
* Fixed Vryko's vegvisir spawning + altar
* Redone colliders for a lot of monsters
* Fixed Prowler not giving riding skill
* Fixed attack range for Asmodeus
* Fixed raspberry bug for black bear taming/feeding
* Fixed bugmeat+foxmeat bug for prowler taming/feeding

## V1.1.7

* Attempt at fixing Svalt's doorscript errors, feedback appreciated
* Fixed fireball velocity and added a dead timer on Burning Hunger summons
* Fixed Svalt not dropping his trophy
* Reworked Frostmancer monster for Deep North with new attacks and health values
* Nerfed Ice and fire drake health pools by 20%
* Ancient shaman will now spawn root at it's target instead of random targetting

## V1.1.6

**The devourer of dreams awaits his release!**

![Svalt ](https://i.imgur.com/rA1sT95.png)

* Added new mini-boss to the Black forest biome, meet the banished monstrosity: Svält -> BIG shoutout to Azumatt for helping me out with the boss fight location!
* Added a new greydwarf shaman variant that guards the sealed tomb of Svält
* Fixed Lava golem's nova attack
* Altered some visual effects on monster attacks
* Added new status effects to Scorpid attacks
* Added new status effects to Scorched pincer attacks
* Changed Leatherscraps drop from Razorbacks to always be minimal 2
* Fixed LOD on Bears
* Bears can now swim normal instead of submerging like submarines
* Increased drop rates for current mini-bosses to drop weapons from 2-6% to 8-10% to make it more rewarding to summon and kill em
* Added vegvisir pin script to Monstrum's altar locations
* Increased spawn altitude for Vrykolathas altar and vegvisir in an attempt to prevent them from spawning under water

## V1.1.5

Hot fix patch

* Fixed game crashing when loading with Polish localization

## V1.1.4

Hot fix patch

* Fixed Upgrade world location generation to now only generate Monstrum locations

## V1.1.3

**The harbinger of the underworld awaits your challenge!**

![Vrykolathas ](https://i.imgur.com/w3HMM5l.jpg)

Be sure to re-use instructions for adding locations to your world to fully enjoy them on your existing world!

* Added new mini-boss to the Swamp biome, meet Hel's champion: Vrykolathas 
* Added new Wraith enemy that only spawns at the altar of Vrykolathas at night
* Added new frozen mammoth bones location to the Deep North with Fenring spawns
* Added Primal fenris hair bundle to Deep North Fenrings droptable
* Ballista trophy target now works thanks to Coemt! <3
* Fixed Fox chase distance
* Buffed Sythrak damage slightly
* Buffed Frostmancer health pool slightly
* Ice stalker serpents will now bite off chunks of terrain with their melee attacks
* Fixed vegvisir not working bug
* Fixed idle animation timers to have less noisy animals (Bears,Prowlers,Pridetusk)

## V1.1.2

* Added new flamehole location to the Ashlands with imp spawns, use the instructions for adding locations to add these new fireholes to your existing world

## V1.1.1

* Update fix for new Valheim patch
* Fixed monster resistances, Majestic added em to the wiki
* Fixed end game food bug that prevented you from refreshing the food when the icon starts flashing, thanks Azumatt <3!

Don't worry. I'm still around to keep my mods updated should the latest patch break them!

## V1.1.0

* Removed premium paywall
* Overhauled Jotunn berserker completely
* Fixed Mammoth taming FX
* Fixed all tameable breedings bugs
* Added Asmodeus vegvisirs
* Fixed Asmodeus hitbox and chase distance
* Fixed Crawler hitbox
* Fixed Dimetrodon flamebreath animation
* Fixed some broken localization
* Added Warfare locations to Monstrum

Due to personal life situations I have decided to step away from Valheim modding for now and remove paywall for my content and share my work with everyone.

I do plan to comeback and continue development on my mods on a more chilled pace at some point. When that is I don't know yet. 

I'd like to thank all my supporters and friends who've made it possible for me to develop my mods to the state they're in, I couldn't have done this without you!

## V1.0.9

Final hot fix patch for real now :') !

* Fixed creature scaling so you can still mount them with CLLC extra stars!
* Fixed idle roar animation for Prowlers

## V1.0.8

Small hot fix patch!

* Fixed Arctic wolves ragdoll bug
* Fixed Asmodeus loot tables
* Fixed Topaz and Sapphire level loot multipliers

## V1.0.7

* The long awaited Thunderstore RELEASE!
* New mounts! You can now craft saddles and mount Razorbacks, Bears, Prowlers and Pridetusk mammoths!
* New mini-boss Asmodeus for the Meadows biome has arrived! Be sure to add his new altar location to your world with the upgrade world instructions!
* Added the Crawler to the Swamp biome
* Added the Prowler to the Plains biome, these can be tamed and bred
* Added new foods to fill the stamina and eitr gaps for end game
* Pridetusk mammoth can now be tamed but they can't be bred yet (work in progress)..
* Remade Terroxadus from scratch, animations were terrible
* Increased Fox spawn rate slightly
* Reduced Obsidian golem spawn rate slightly
* Fixed all bear movement
* Fixed ice drake colliders
* Fixed mammoth movement animation slightly
* Fixed some loot drop rates for end game
* Fixed some old trophies
* Fixed vegetation spawning in locations
* Fixed all breeding and taming timers

More to come soon after the break, stay tuned!
