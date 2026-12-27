---
title: Armory changelog
description: Every Armory release and Early Access patch, newest first.
---

Every Armory release, newest first. The same text ships as CHANGELOG.md with the mod.

:::note
Please always delete/move your old Therzie.Armory.cfg file to apply the latest changes!
:::

## 1.5.1

* Requires TherzieLibrary 1.0.4
* Server and players all need 1.5.1
* Upgrading armor at the Armory no longer gives a weaker piece: the new piece starts at the quality that keeps at least the armor of the piece you used (e.g. an Iron Scale Mail at quality 4 gives Warrior's Scalemail at quality 4)
* Crafting no longer uses up the armor you are wearing when you also carry a spare piece; if the worn piece is used, it is taken off properly
* The Blackmetal, Carapace and Flametal Vidar chests and the Blackmetal and Carapace Fenrir chests keep the frost resistance of their base chest
* Every Fenrir piece gives +3% movement speed, like the vanilla Fenris set (was +2%, the hood 0%)
* Run stamina set bonuses (Stag, Fenrir, Hunter, Rogue and Legion sets) work again
* Stag set jump bonus works in every direction, not only forwards and backwards
* The Iron Rogue set raises Knives again
* Both Hunter hoods hide your hair, like the other Hunter hoods
* The Blackmetal-reinforced Raider Helmet has its spikes back
* The Armory finds a forge only as far away as its forge improvements count (was 30 m, so the forge level could stay at 1)
* With Monstrum, the material swap keeps the amounts you set in the config
* Fixed "A iron reinforced, leather tunic"
* Removed unused texts that clashed with other mods
* Thanks to a detailed community bug report

## 1.5.0

* Made compatible with Warfare 2.0.0 and the new TherzieLibrary, both are required (shared materials now live in the library under the same names)
* Fixed the Carapace-reinforced Assassin's Hood, Fenrir Hood and Warrior's Skullcage asking for Venomous Fang, an item that no longer exists: they now use Mandible, like the Carapace-reinforced Raider Helmet
* Fixed upgrade costs that were twice as high as the rest of their set: Blackmetal-reinforced Raider Helmet (Black Metal 25 to 12), Iron-reinforced Raider Trousers (Iron 12 to 6), Flametal-reinforced Halberdier's Greaves (Eitr 8 to 4)
* Evened out three more upgrade costs with the rest of their set: Carapace-reinforced Vidar Visage (Dark Crystal 4 to 3), Frosted Leather Hunting Hood (Wolf Fang 4 to 3), Flametal-reinforced Vidar Hide Leggings (Flametal 12 to 15)
* Without Monstrum, the Razorback set and the Silver and Blackmetal Hunter pieces ask Troll Hide, Bone Fragments, Wolf Pelt or Needle instead of the Monstrum materials (before, those costs fell away and the Razorback chest cost only Bronze). With Monstrum nothing changes
* Fixed Gjalls getting one more Bilebag drop every time a world was loaded in the same game session
* Fixed the spelling of the Assassin's set (was "Assasin's"). The config sections of these 15 items are renamed with it
* Added Japanese, Traditional Chinese, Turkish and European Portuguese translations
* Completed the French, Italian, Korean, Brazilian Portuguese, Spanish and Thai translations (18 to 27 texts were still English in each)
* Updated the set bonus percentages in the Chinese, French, German, Italian, Korean, Polish, Brazilian Portuguese, Spanish and Thai texts: they still showed the values from before the rebalance
* Renamed the Brazilian Portuguese file to Armory.Portuguese_Brazilian.yml: under its old name the game never loaded it (you can delete an old Armory.Portuguese.yml)
* New README with a first look at Armory 2.0: completely new, custom made armor sets are on their way!

## 1.4.3

* Removed unnecessary log spam from server installs
* Patched to fix audio effect issue with StartupAccelerator installed
* Fixed capes clipping through character

## 1.4.2

* Fixed config bug

## 1.4.1

* Bug fixes

## 1.4.0

* Updated for Valheim 1.0
* Patched defect causing Steamworks error due to language not being set
* Patched sound effects ignoring in-game volume settings
* Repaired ArmorRogueChest_TW collider
* Customized PieceManager to fix duplicate categories in the build menu

## 1.3.0

Small christmas update, happy holidays vikings!

* Stag armor remake

![Armory Stag remake showcase](https://i.imgur.com/NOD4PoO.png)

## 1.2.9

* Updated LocationManager
* Fixed broken localizations
* Updated translations for Russian

## 1.2.8

* Fix for broken shaders

## 1.2.7

* Update fix for PieceManager

## 1.2.6

* Update fix for Bog Witch Valheim update
* Separated translation localizations built within the mod into a separate folder "TherzieTranslations" that goes in your config folder 

## 1.2.5

Be sure to DELETE your old config to apply this fix!

* Fixed more broken recipes and stats from the previous update.

Thanks for your keen sight Majestic!

## 1.2.4

* Fixed some broken recipes and stats from last update

## 1.2.3

* Remake of status effects on all armors due to old setup being too unbalanced
* Slight nerf on Rogue armor total, slight buff on Fenrir armor total

## 1.2.2

Small hotfix patch!

* Fixed loading times for Linux servers
* Fixed crafting recipe for Ymir belt

## 1.2.1

![Armory showcase5](https://i.imgur.com/q8Ht4NG.png)

* Added a complete new armor set: Hunter armor for Bow/Xbow users
* Shaved off a large size of junk
* Rebalanced new set bonus for all armors
* Updated to latest PieceManager for improved load times
* Fixed movement speed on Rogue set
* Removed the old Bear helmets

## 1.2.0

* Fixed Stag armor set name bug
* Changed armor values for Fenrir sets and buffed with 2% movement speed on all three slots
* Buffed Rogue sets with 1% movement speed on all three slots
* Disabled Deep North armors till I have more time to fix new sets
* Removed mage armors, new versions will be added to Wizardry mod later

## 1.1.9

* Update for latest Valheim patch
* Fixed broken shaders

## 1.1.8

* Added a fancy new changelog
* Updated German translations
* Increased Armory forge extension connection range

## 1.1.7

* Added Black Trollhide cape to the Troll set so you no longer lose the set effect
* Moved Black bear helmet from the forge to the Armory station
* Lowered Bilebag cost on Carapace warrior chest
* Updated Chinese and Polish translations

## 1.1.6

* Added OpenGL support for all my mods
* Added extra translations

## 1.1.5

Be sure to delete your old Armory config for these changes!

* Fixed localization typo on the Razorback chest piece
* Changed Ullr armor, nerfed the armor down, removed pierce weakness and it's now the craftable and upgradeable archer set for end game, this fixes the repair bug also
* Fixed ReginEssence_TW error on startup
* Fixed last bits of Russian translations

## 1.1.4

* Fixed some clumsy typos on last patch

## 1.1.3

Be sure to delete your old Armory config for this 

* Updated Polish translations
* Added Razorback set for early game Atgeir/spears

## 1.1.2

Heard you love updates, here's another!

* Final fix for the gem bag bug, old created 1-slot gem bags will not be magically fixed, you need to make a new one. Thanks Blaxxun!

## 1.1.1

* Fixed Jewelcrafting gem bag slots bug
* Reduced config size to avoid potential server config sync timeout
* Moved Armory to the Warfare hammer category tab for real now! Be sure to re-loot the required materials

Please make sure you have deleted your old Armory config so you don't get bugs!

## 1.1.0

* Jewelcrafting errors fixed, thanks Blaxxun!
* Moved Armory to the Warfare hammer category tab, be sure to re-loot the required materials

Please make sure you have deleted your old Armory config so you don't get bugs!

## 1.0.9

* Updated dependencies for Valheim update
* Jewelcrafting users will no longer lose sockets when upgrading an armor piece to the next tier, thank you Blaxxun!
* Fixed Tyranium raider chest piece missing material
* Removed Warfare:Fire and Ice dependency, added it by accident last update

## 1.0.8

* Fix for Valheim update
* Removed Keymanager completely, it's served it's purpose for me and it does more harm than good at the moment, this will allow players to use my mods offline and probably solve connection issues for some
* Added crossbow bonus to Ullr set for now till I create new sets

## 1.0.7

* Fixed missing collider on silver Warrior helmet
* Fixed all hidden hair bugs on all helmets

## 1.0.6

* Update for Valheim patch
* Fixed textures for Tyranium rogue set
* Changed materials for Tyranium Fenring armor to now use Primal Fenris hair bundle material
* Moved all armor pieces from Warfare mod to the Armory mod, recipes have stayed the same. More design planned over time
* Removed black dye from all recipes and changed for vanilla materials

## 1.0.5

* Update fix for new Valheim patch

Don't worry. I'm still around to keep my mods updated should the latest patch break them!

## 1.0.4

* Buffed durability on all end game armors
* Changed stealth still to knife skill on Assasin set
* Lowered crafting cost for the first pieces of armor of all sets
* Updated Vidar blackmetal helmet model and added extras details on all Vidar sets

Due to personal life situations I have decided to step away from Valheim modding for now and remove paywall for my content and share my work with everyone.

I do plan to comeback and continue development on my mods on a more chilled pace at some point. When that is I don't know yet. 

I'd like to thank all my supporters and friends who've made it possible for me to develop my mods to the state they're in, I couldn't have done this without you!

## 1.0.3

* Fixed obfuscation error that caused Windows Defender trojan alert
* Fixed Tyranium Raider set recipes
* Fixed localizations for Russian
* Changed the magi armors recipe from Mage table back to the Armory

## 1.0.2

* Fixed forge extension range
* Fixed Stag armor recipes
* Fixed placement of the Armory forge
* Fixed some typos
* Changed Mistlands and higher armor sets back from Black forge to Armory to keep it all together in one station

## 1.0.1

* Fixed Piecemanager error, thank you Azumatt!!

## 1.0.0

* Release the re-write kraken!
</details>
