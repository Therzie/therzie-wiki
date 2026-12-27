---
title: Wizardry changelog
description: Every Wizardry release and Early Access patch, newest first.
---

Every Wizardry release, newest first. The same text ships as CHANGELOG.md with the mod.

:::note
Since 1.3.0 there is no need to delete your Therzie.Wizardry.cfg anymore: values you never changed follow the new defaults, your own changes are kept.
:::

## 1.3.1

* Server and players all need 1.3.1.
* Set eitr rebalanced: a full mage set now gives 10 (Black Forest), 15 (Swamp), 20 (Mountain), 25 (Plains) or 30 (Mistlands) eitr, was 20 to 40. Still enough for the primary attack of its own staff. Values you changed in the config are kept.
* The vanilla Eitr-weave set (30 eitr) and Embla set (35 eitr) now give set eitr too, as the next steps after the Wizardry sets.
* Staff bases hit creatures on slopes and at head height again (attack heights like the vanilla battleaxe since Valheim 1.0).
* Wizardry creatures no longer slide around on ice; they grip like the vanilla wolf.
* Sheep trophy moved: it shared its place on the trophy screen with the Jotun Warrior trophy.
* Run stamina bonuses of the circlets, the Speed potion and the speed scroll work again.
* The Fenring Mage no longer spawns deep underground.
* Sheep bite every time instead of doing nothing one in three times.
* Mushrooms can be harvested with a scythe and raise Farming.
* Spell circles and Black Forest roots disappear for every player and no longer stay behind.
* Spell sounds are no longer played again for other players.
* No more pink feathers on the wizard table bookcase or pink sparks on the support spell; the Corrupted Dvergr mage staff effects have their materials back.
* The summon limit message names the right limit again.
* Seekers no longer log an error on every flight step.
* Missing sounds and effects filled in (backstab, snow footsteps, poison hit).
* Staffs keep the eitr cost reductions of other mods (Epic Loot); the secondary attack costs its own eitr.
* Fixed ovens and fermenters getting duplicate Wizardry entries after every world load.
* Thanks to a detailed community bug report.

## 1.3.0

**Highlights**
* Capes work again: all five mage capes now use the new cloth of Valheim 1.0
* A full mage set now gives you 20 to 40 eitr, even without food
* More mushrooms in the wild, and they grow back faster
* Many recipe fixes, and cheaper upgrades for robes, circlets and staffs

**Before you update**
* Server and players all need 1.3.0. Older versions cannot join
* You no longer have to delete your config: values you never changed get the new defaults, and your own changes stay

**Eitr and staffs**
* New: a full set (hood or enchanted circlet, robe and jersey) gives base eitr. Novice 20, Scholar 25, Magus 30, Wizard 35, Electromancer 40. You can change it per set in the config, under `2 - Set eitr`
* Fixed the eitr cost of the secondary attack. Since Valheim 1.0 the game charged the lower cost of the primary attack, now all five elemental staffs use their own cost again. Your primary attack works on set eitr alone, for the secondary you want to eat something

**Mushrooms**
* Witcheye, Deathcap, Wizardbutter and Devilstongue now grow in groups of 2 to 3, spread over the biome. You will find two to three times as many
* Picked wild mushrooms grow back after 4 hours (was 12 to 20)
* The new groups only appear in areas nobody has explored yet

**Upgrading**
* Robes cost about half the metal per upgrade, and enchanted circlets cost less too
* The five elemental staffs and the Firestarter need 1 scroll per upgrade (was 2), and the Tempest Staff no longer asks for Gjall trophies
* The Novice set, the Evergrowth Staff and the enchanted Bronze Circlets can now be fully upgraded in the Black Forest
* Enchanted Iron and Silver Circlets and the Firestarter no longer need a crafting station level from a later biome

**Recipes**
* Electromancer Robe: Carapace and Scale Hide instead of Black Metal and Lox Pelt
* Electromancer Cape: Feathers instead of Needles
* Magical Carapace Ring: 4 Queen shards instead of a Bilebag
* Magus Cape: 4 Silver (was 1)
* Mountain Buffet: Freeze Gland instead of Serpent Meat
* Plains Buffet: needs a level 4 Cauldron, like the soup of the Plains
* Honey Glazed Eitr Berry: 3 Honey (was 6)
* Enchanted Carapace Circlets: 16 armor (was 14), the same as the hood
* With Monstrum installed, the Bronze Hunter and Sneak Circlets ask for its materials only when you craft them, not for every upgrade

**Serving Tray**
* All soups, plates and desserts of Wizardry can now be placed on your table with the Serving Tray, like the dishes of Valheim

**Languages**
* New: European Portuguese
* Brazilian Portuguese: two missing texts added
* The Speed potion text now shows its real duration of 60 seconds (English and Chinese said 16)
* The Magical Carapace Ring text now says +7 blood magic, the bonus the ring really gives (it said +5)
* The Stoneskin potion text now names pierce too, the resistance it already gave

**Fixes**
* Fixed boss shards being added to the boss drops again every time you loaded a world in the same game session
* Fixed recipes that looked for gems that no longer exist when other mods of mine are installed
* Fixed a spawned Gnarly Staff base not working as an ingredient
* Potions and scrolls: one active Wizardry potion no longer blocks all others for its whole duration (an Oxen potion blocked them for 30 minutes). Instead, after a buff potion you wait 5 minutes before the next one, and after a scroll 5 minutes before the next scroll. Eitr meads and rejuvenation potions work like the meads of Valheim
* Arcane scroll 'Destruction': gives the +10% fire, frost and lightning its text shows. Before, elemental magic got a second 10% on top

## 1.2.3

* Removed unnecessary log spam from server installs
* Patched to fix audio effect issue with StartupAccelerator installed
* Fixed creature spawns to work with latest Valheim spawn system changes
* Fixed capes clipping through character

## 1.2.2

* Fixed config bug

## 1.2.1

* Bug fixes

## 1.2.0

* Updated for Valheim 1.0
* Patched defect causing Steamworks error due to language not being set
* Patched sound effects ignoring in-game volume settings
* Customized PieceManager to fix duplicate categories in the build menu

## 1.1.8

* Updated ServerSync for Valheim update
* Fixed Tarmancer broken shader on AOE
* Moved Wizard armors from Weaving loom to Wizard table -> You can now upgrade your Wizard armors in BF
* Removed extension levels for Weaving loom

## 1.1.7

* Fixed Vulkan and Mac shader issues for mushroom vegetation
* Remade main attack for Chaos staff due to multiplayer bugs, meteor attack on secondary no longer hurts other players
* Remade main attack for Crystal staff due to multiplayer bugs, healing attack on secondary no longer applies spirit damage to enemies/undead
* Removed movement penalty on all Wizardry armors
* Nerfed Tarmancer from 4 golems to only 1 golem
* Tarmancer tarred on attacks now only slows and no longer applies the fire weakness effect
* Summoned roots no longer block doorways
* Fenring mage no longer jeets you to the other side of the map when using his frost slam attack
* Nerfed damage on Corrupted Dvergr Mage and the Summoned Seeker
* Nerfed damage on Fuling Mage and changed some attacks
* Removed the half baked Azu API Ring slots

## 1.1.6

* Fixed tooltip for meads

## 1.1.5

* Updated LocationManager
* Updated Russian translations

## 1.1.4

* Fix for broken shaders
* Moved Imp and Golem staff to Wizard table, you can now repair Tarmancer staff
* Fixed Arcane Anvil position
* Updated Russian translations

## 1.1.3

* Update fix for PieceManager
* Wizard butter mushrooms can now grow in cold weather
* Added additional crafting recipes for Enchanted Wood on the Arcane Anvil

## 1.1.2

* Update fix for Bog Witch Valheim update
* Added new crafting recipes for shards, thank you Majestic!
* Fixed food values on all Buffet food
* Rebalanced the main and secondary attack damage on all staffs
* Removed the offset on staff main attacks
* Nerfed summoned root health slightly
* Added a destruction timer to summoned minions
* Moved meads to the new Mead Cauldron piece
* Fixed Deathcap mushroom spawn altitude for Swamp biome
* Separated translation localizations built within the mod into a separate folder "TherzieTranslations" that goes in your config folder

## 1.1.1

Another hot fix patch in between, main focus is on WarfareFireAndIce + DeepNorth mods!

Be sure to wipe configs to apply all changes.

* Buffed shard drops for all mages, they can now drop 1 to 2 shards
* Buffed spawns for Fenring mages in Mountain biome
* Fixed Black forest staff max root summons for multiplayer Wizardry, you can now summon a max of 5 roots at high level Elemental magic
* Black forest staff roots now slightly increase Elemental magic skill on attacks
* Fixed Tarmancer repair and added 1 additional Tar golem summon at 80 skill
* Fixed Plains staff main attack dealing more damage than intended
* Nerfed range on Goblin mage Meteor attack and removed pickaxe damage
* Nerfed damage on Goblin mage Lightning orb attack and the DOT it leaves on impact
* Increased slow effect on Swamp staff

## 1.1.0

Hot fix patch!

* Fixed loading times for Linux users
* Buffed Swamp staff with better attacks
* Buffed Mountain staff frost damage
* Removed knockback from Fenring wizard frost slam

## 1.0.9

* Fixed several Znetview errors
* Fixed altitiude spawning for several creatures
* Added buffs to all of the wizard capes
* Changed Tarmancer arcane anvil level from 4 to 6

## 1.0.8

* Updated Chinese translations

## 1.0.7

* All magic shards are now a 100% drop on all mage monsters
* Fixed prefab typos
* Removed GlobalKey spawn requirement for Blackhorn sheep
* Slightly upped spawn chances for all mage enemies

## 1.0.6

* Fixed Lumberjack potion from 2500% Chop damage to 25% Chop damage
* Increased spawns for Mage enemies during the day
* Buffed + balanced potions and scrolls with extra stats and increased duration time
* Fixed translation error

## 1.0.5

* 

## 1.0.4

* Updated PieceManager to latest release for better load times
* All Wizardry foods have been rebalanced in values
* Fixed Summoned Seeker error spam
* Added a new frost AOE main attack to the Crystal staff, moved the AoE Spirit/Heal to secondary attack
* Removed raw damage from Evergrowth staff and added spirit damage
* Rebalanced root spawns, they now spawn at your feet, 4 roots max and they gain a star at higher elemental magic
* Removed melee attack from Helimp, lowered cooldown for fireball attack, lowered damage, lowered required blood magic level for spawns and levels
* Circlets are now a part of the Spellslinger set and can be swapped around for their extra bonus
* Increased armor on circlet tiers following the armor on Spellbinder tiers
* Circlets can now be upgraded for more armor
* Changed eitr regen enchanted circlets to stamina movement reduction enchant
* Added sneak stamina reduction to sneak circlet enchant
* Increased shard drops by mage enemies, early game now gives a 100% drop, scaling down slightly at Mountain biome
* Removed Global key requirements for Mage enemies to spawn
* Small buff to droprates for Enchanted wood
* Changed Crystalline core Arcane anvil level requirement from 4 to 5
* Added raw meat drop to Blackhorn sheeps
* Reduced Queen shard drop rate from vanilla Dverger mages from 50% to 15%
* Lumberjack potion now grants +10 Woodcutting skill and 25% Chop damage
* Fixed hidden errors

Sadly no fixes yet for the custom ring slots that come with Azu's Extended Inventory mod. Azu is working on a fix, be patient and wait for the update on that mod!

## 1.0.3

* Added Azu's extended inventory API to Wizardry for custom Ring slots and future custom slots, thank you so much Azu!!
* Added Italian and Portuguese translations
* Blackhorn sheep are now commandable
* Final fixes for Blackforest staff:
-Main attack: slightly increased damage
-Secondary attack: lowered mana cost, you can now summon two roots which get stronger with more Elemental magic skills
* Added small portion of Eitr regeneration percentage on the Eitr plate foods
* Upped durability for all staffs

## 1.0.2

* Summoned minions no longer take spirit damage from the Mountain staff
* Attempt at fixing player healing with Mountain staff, feedback appreciated
* Black Forest staff's root spawn now gets better with higher elemental skill
* Reduced Greydwarf mage night spawner minimum center distance from 800 to 200
* Increased drop chances for magical shards
* Reduced Eitr cost of all staffs slightly to make early game more playable
* Increased drop chances for enchanted wood slightly

## 1.0.1

* Increased drop rates for Enchanted wood, added the drop data on the wiki
* Summoned Helimp's now gain a level at high Blood magic skill
* Fixed Tar golem not gaining levels at max Blood magic skill
* Fixed hidden errors
* PieceManager update
* Fixed Polish localization
* Re-added OpenGL and Vulkan support

## 1.0.0

* Release the Kraken!
