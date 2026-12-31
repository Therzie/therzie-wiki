---
title: Warfare changelog
description: Every Warfare release and Early Access patch, newest first.
---

Every Warfare release, newest first. The same text ships as CHANGELOG.md with the mod.

:::note
Upgrading from 1.9.x: make a backup of your world first. Your old Therzie.Warfare.cfg is kept as Therzie.Warfare.cfg.1.9.bak and a fresh config is written on the first start.
:::

## 2.0.5

* Added Alt + 1, 2, 3... to swap between the arrows, bolts and throwing weapons in your quiver or throwing belt (key can be changed in the config)
* Added a config to turn off the smoke of a greatbow perfect shot
* Added a config to turn off quivers and throwing belts, or only their slot in ExtraSlots, EquipmentAndQuickSlots and AzuExtendedPlayerInventory
* Fixed the quiver slot hanging outside the EquipmentAndQuickSlots panel, all slots now line up in one smaller panel
* Fixed greatbows ignoring draw speed bonuses from other mods (Jewelcrafting, Epic Loot)
* Splinter and the Arcane nova no longer stack on the same cast of a staff
* Added the Tempest Staff from Wizardry to the Runeforge
* Runeforge infusions and upgrades now cost the crystal of their own level: Dark (Mistlands), Volcanic (Ashlands) or Glacier (Deep North)

## 2.0.4

* Fixed two Rotten Draugr Capes poisoning each other endlessly in PvP
* Fixed Fortress chests not refilling for other players with Multi User Chest
* Fixed the fists secondary attack missing small and flying creatures
* Multi-Shot deals less damage when released without charging
* Renamed leftover Eitr Infusion texts to Runeforge

## 2.0.3

* Requires TherzieLibrary 1.0.4
* Fixed melee weapons missing creatures on slopes and at head height
* Fixed animation effects playing twice
* Fixed Nord battleaxes not being able to chop Deep North trees
* Rotten Draugr Cape has a new effect, Rotting flesh: melee attackers take poison damage. The cape can now also be upgraded
* Fixed Fortress chests deleting items you put in them
* Fixed pickaxe arrows and bolts not digging
* Fixed several effect, sound and icon bugs (thrown axes, Moder greatbow, Fletcher Table, fists)
* Better compatibility of quivers and Eitr Echo with other mods
* Chitin weapons now deal 15% of their damage as pierce
* Multi-Shot arrows now fly on like normal arrows
* Added buttons to convert Rune Power I, II and III at the Runeforge
* Runes and essences crafted at the Runeforge now count for the craft all items achievement
* Added a config to allow the Grappling Hook in the Ashlands Fortress (off by default)
* Added a config to turn off the Warfare axe tiers for trees and go back to vanilla
* Warfare Fire and Ice and Monstrum Deep North are not supported with Warfare 2.0
* Thanks to the community for a detailed bug report

## 2.0.2

* Requires TherzieLibrary 1.0.3
* Fixed the vanilla craft all weapons achievement, with a new config to count vanilla or Warfare weapons
* Fixed build camera mods losing their range with the Long Arm infusion
* Bows and crossbows switch from zoom to block when an enemy is close
* Multi-Shot: narrower fan and less shaking while charging

## 2.0.1

* Requires TherzieLibrary 1.0.1.
* New bow secondary **Multi-Shot** (Bronze bow and up, vanilla Huntsman bow and up) replaces Eagle Eye: charge to fire a fan of 3 to 7 arrows; reach and damage grow with the charge.
* Bows no longer lose 15% base damage.
* Fletcher Table needs 4 Bronze; Meadows and Bone tier bows and ammo are back at the Workbench.
* Every scythe has its own description.
* Less lag from Runebound Hunters.

## 2.0.0

Warfare 2.0 is a full rebuild. This is what it does differently from 1.9.6.

**New**
* **TherzieLibrary** 1.0.0 is required (mod managers install it for you). The materials and systems my mods share live there now, so Monstrum, Armory and Wizardry no longer need Warfare.
* **Every weapon redesigned and rebalanced** over 12 tiers, from Flint to Nord. Nord (Deep North) is a new tier.
* **New animations, primary and secondary attacks** for every weapon family, with tier based stamina.
* **Scythes:** a new weapon class with its own skill, 11 scythes from Bone to Nord.
* **Boss weapons:** the vanilla bosses drop their own weapon.
* **Runeforge:** gems and essences go into the weapon you already have, and runes infuse weapons, shields, quivers and belts.
* **Nord weapons** are cast at the Frost Foundry from moulds. Haldor sells moulds for Ancient Coins.
* **Black Forge extensions:** Dwarven Eitr Anvil and Dwarven Eitr Grinder.
* **Crystal veins** to mine in the Mountain, Mistlands, Ashlands and Deep North.
* **Runebound elites:** tougher foes that drop a rune.
* **Minor lingering healing mead.**
* Translations in 16 languages. New: Japanese, Traditional Chinese and Turkish.
* Works on Mac and native Linux.

**Changed**
* Bows, greatbows and crossbows from the Mistlands up are made at the Black Forge. Arrows and bolts stay at the Fletcher Table.
* Throwing axes are a durability weapon instead of a stack.
* Gem weapons are no longer crafted as separate weapons: the vanilla gem weapon recipes are hidden and the gem goes into the socket at the Runeforge. Vanilla gem weapons you own keep working.
* The vanilla Iron Sledge, Battleaxe and Crystal Battleaxe are hidden from crafting, because Warfare has its own versions (`2 - Gameplay`).
* Ashlands trees need an axe of tool tier 5, Deep North trees tier 6.
* With Monstrum installed, recipes ask Monstrum trophies and materials (`1 - General / Monstrum items in recipes`).
* Epic Loot, Jewelcrafting and Path of Valheiman take priority over Runeforge infusions with a similar effect (`6 - Compat`).
* New server synced config. The changes to vanilla items are listed in the README.
* Console command `warfare help`.

**Removed**
* Pickaxes, except the new Obsidian Silver Pickaxe for Pristine Crystal veins.
* The old runes and gems: the 11 runes (Algiz, Ber, Dagaz, Eihwaz, Fehu, Jara, Mannaz, Othala, Perth, Raidho, Thurisaz) and the 6 gems (Amethyst, Diamond, Emerald, Onyx, Sapphire, Topaz).
* Materials: Ancient Scroll, Essence of Freyja, Goblin Scraps, Black Dye, Venomous Fang and Ancient Artifact.
* Weapons and shields: Blackmetal Scimitar, Blackmetal Scimitar Swords, Knifewrench, Trollbone Battlehammer, Trollbone Bow, Warfare's Demolisher and Stagbreaker, Heartrender, Obsidian War Pike, Buckshot, Emerald and Amethyst Crystal Battleaxe, Bronze and Iron Spiked Cudgel, Crude Crossbow, Blood Drinker, Doombringer, Blackmetal Daggers, Giant Club, Viper, the dual-wield Blood Thirster, Bronze Tower Shield, Carapace Scale Dome, Barnacle Shield, Chitin Buckler, Chitin Tower Shield and Silver Buckler.
* Antler Bolt, Poison Bolt and the Medium lingering stamina mead.

**Loading an old Warfare world**
* Removed items disappear from inventories, chests and item stands.
* A stack of throwing axes keeps one axe.
* The old Black Forge extensions disappear, so the Black Forge drops back to level 1. Build the Dwarven Eitr Anvil and Dwarven Eitr Grinder to raise it again.
