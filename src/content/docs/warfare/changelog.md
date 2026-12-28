---
title: Warfare changelog
description: Every Warfare release and Early Access patch, newest first.
---

Every Warfare release, newest first. The same text ships as CHANGELOG.md with the mod.

:::note
Upgrading from 1.9.x: make a backup of your world first. Your old Therzie.Warfare.cfg is kept as Therzie.Warfare.cfg.1.9.bak and a fresh config is written on the first start.
:::

## 2.0.3

* Requires TherzieLibrary 1.0.4.
* Melee weapons hit creatures on slopes and at head height again: Warfare swords, axes, clubs, knives, polearms, spears and fists use the same attack heights as vanilla since Valheim 1.0.
* Animation effects play once instead of twice, so some attacks may sound a bit quieter.
* Nord battleaxes can fell the Deep North trees (tool tier 6, like the Nord axes).
* Rotten Draugr Cape has a new effect, "Rotting flesh": creatures that hit you in melee take poison damage (5, +2 per quality level; config "5 - Balance"). The old shorter poison effect is removed.
* Rotten Draugr Cape can be upgraded at the Forge of Potential.
* Fortress chests no longer delete items you put in them; they only refill when empty.
* Pickaxe arrows and bolts dig again.
* Thrown axes keep spinning at high frame rates.
* Moder greatbow icicle impacts no longer stay in the world.
* Fletcher Table ring is no longer pink.
* Dvergr fists special: the sound is only heard close by instead of everywhere.
* Bronze fists: the delayed hit sound also plays in the first world you load.
* Quivers and Eitr Echo work better with other mods.
* Chitin weapons are extra sharp: the Chitin swords, axes, battleaxe, scythe, fists, throwing axe, maces, battlehammer and sledge deal 15% of their slash or blunt damage as pierce instead (same total; config "5 - Balance / Chitin pierce share").
* Multi-Shot: the arrows fly on like normal arrows instead of vanishing at the end of the lines (up to about 50 to 70 m when aimed up).
* Runeforge Rune Power: buttons above the action button to choose the source (from trophies, up from the level below, down from the level above), so converting Rune Power I, II and III is easy to find.
* Runes and essences crafted at the Runeforge (also Thunderblood and Frostfire) now count for the "craft all items" achievement.
* New config "2 - Gameplay / Grappling hook in the Ashlands Fortress" (default off): turn it on to let the vanilla Grappling Hook attach to the fortress walls again.
* Warfare Fire and Ice and Monstrum Deep North are not supported with Warfare 2.0: they do not run on the current Valheim version.
* Thanks to a detailed community bug report.

## 2.0.2

* Requires TherzieLibrary 1.0.3.
* The vanilla achievement for crafting every weapon can be done again. New config option "Craft all weapons achievement": Vanilla (Warfare weapons do not count; a vanilla weapon Warfare hides counts when you make it the Warfare way, e.g. a Bloodstone socketed at the Runeforge or the Warfare Iron Sledge) or Warfare (only the Warfare weapons count).
* Build camera mods keep their range with the Long Arm infusion.
* Bows, greatbows and crossbows: the right mouse zoom (crossbow: the sight) turns into a normal block when an enemy is close in front of you (within 4 m), and zooms again once it is 5.5 m away, also while you keep both buttons held.
* Multi-Shot: the arrows fan out 35% narrower, the bow only trembles once the charge is full, and the cape no longer shakes or clips through the armour while charging.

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
