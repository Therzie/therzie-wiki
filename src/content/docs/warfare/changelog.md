---
title: Warfare changelog
description: Every Warfare release and Early Access patch, newest first.
---

Every Warfare release, newest first. The same text ships as CHANGELOG.md with the mod.

:::note
Upgrading from 1.9.x: your old Therzie.Warfare.cfg is backed up as Therzie.Warfare.cfg.1.9.bak and a fresh 2.0 config is written on the first start.
:::

## 2.0.0

Warfare 2.0 is a full rebuild of Warfare. This list compares it with Warfare 1.9.6.

**Dependencies**
* New required dependency: **TherzieLibrary** 1.0.0 (mod managers install it for you). The systems and items that Therzie's mods share moved out of Warfare into the library: the shared materials (Rotten Pelt, Grizzly Pelt, Razorback Leather, Razorback Tusk, Prowler Fang, Lox Bone, Dark Crystal, Troll Bone, Black Jute) under the same item names, the new gems (Cinderstone, Amber, Moonstone), the crafting filter, the scythe kit and Scythes skill, the attack animation sets and the hip holster. Nothing is lost in existing worlds.
* Other Therzie mods now build on TherzieLibrary instead of on Warfare. The next Monstrum and Wizardry (2.0) no longer need Warfare, and neither does Monstrum 1.7.0. Armory 1.5.0 still requires Warfare 2.0.0.

**Weapons**
* Every weapon redesigned and rebalanced over 12 tiers, Flint to Nord. Nord (Deep North) is a new tier.
* New weapon families per tier, new attacks and secondaries, tier based stamina. Durability, tool tiers and stagger follow the vanilla balance.
* New weapon class: **Scythes**. 11 two-handed scythes from Bone to Nord with their own Scythes skill: a sweeping three-hit combo, a charged spin on the secondary (hold to charge) and a timed parry. Every primary hit leaves a Death Toll on the target (up to 3) that the spin reaps for extra damage. Scythes harvest ripe crops like the vanilla Scythe.
* Boss weapons drop from the vanilla bosses. They can be upgraded and repaired with materials of their biome, and above quality 4 at the Forge of Potentials with the idol of their tier. Crafting them is off by default (`5 - Loot / Boss weapons craftable`).
* Bastard swords: charged secondary. Hold to raise the sword, release to strike in the direction of your crosshair, up to x1.35 damage at full charge.
* Dual swords: Blade Ward (the wind-up of the spin parries melee hits from the front) and Tempo (Sword Dance hits add up to +40 % damage to the spin).
* Dual axes: Berserker Leap and Bloodrush (up to 30 % more leap damage as your health drops, stamina back per creature hit).
* Dual maces: Leap Slam secondary and Concussion (the 3rd hit on the same creature within 3 s dazes it).
* Knives and dual knives: Flank, +25 % damage from behind. The dual knife leap hits everything within 2 m of where you land.
* Dual knives from Mistlands up (Carapace, Dwarven, Flametal, Nord) and the Viper Fangs: Shadowstab secondary. Tap for a short step or hold to charge a longer one, a ring shows where you land, then you vanish in smoke and strike, behind the enemy when one is in your aim or at the ring. Heavy armor shortens it. Option `2 - Gameplay / Dual knife secondary` (PerTier, ShadowstabAll, LeapAll).
* Battleaxes: Running Leap secondary. Battlehammers: double spin secondary. Greatclubs: Stormslag secondary. Flametal Fists: charged dash secondary. Throwing axes and javelins: a main attack chain that carries you forward.
* Claymores and the vanilla greatswords swing faster: primary attack +5 %, secondary +7.5 %.
* Dual swords, dual axes and dual maces, the vanilla dual axes included, hang side by side on the back instead of crossed.
* Throwing weapons: when an enemy you aim at stands in melee range, the right mouse button blocks instead of zooming.
* New option `2 - Gameplay / Fists use the vanilla kick secondary`.

**Crafting and stations**
* New Minor lingering healing mead: health regeneration +20 % for 10 minutes (base: 10 Honey, 10 Turnip, 5 Thistle). Minor lingering stamina mead base: 10 Honey, 10 Onion, 5 Blueberries. Lightning resistance mead base: 10 Honey, 10 Barley, 5 Flax.
* The lightning resistance mead and both minor lingering meads can be placed with the vanilla Serving Tray.
* `Monstrum items in recipes` is synced from the server, and recipes ask vanilla items for trophies an older Monstrum does not have.
* Fire Tar Bomb: the burning puddle has orange fire instead of green.
* Fletcher Table: bows, greatbows and crossbows from Mistlands to Nord are made at the Black Forge, their arrows and bolts stay at the Fletcher Table. Every ranged weapon can reach quality 4.
* New Black Forge extensions: Dwarven Eitr Anvil and Dwarven Eitr Grinder.
* Runeforge: infuse weapons, shields, quivers and belts, socket gems, craft runes and essences, turn trophies into Rune Power. A guide behind the ? button explains every step. Skuld's Wager is an optional catalyst that can make an infusion fail or come out stronger.
* The vanilla Iron Sledge, Battleaxe and Crystal Battleaxe are hidden from crafting by default, since Warfare has its own versions. New config `2 - Gameplay / Iron sledge and iron / crystal battleaxe versions`: Warfare, Vanilla (the vanilla three with the Warfare attacks) or Both. Ones you already have can still be upgraded.
* Vanilla gem weapons (Bloodstone, Iolite and Jade Ashlands weapons, Thunderblood and Frostfire Nord weapons) can still be upgraded while their recipes are hidden. At the Runeforge they show their gem in the socket, and an infusion or another gem or essence turns them into the base weapon with that gem, keeping quality, infusion and durability.
* Infusions for every weapon family, with their own sets for scythes, bastard swords and dual knives, pickaxe infusions (Enduring, Prospector, Runebreaker) and Eitr Throwing for throwing belts.
* Nord weapons are made through a cast, a mould and the Frost Foundry. Ancient Coin Exchange: once you have looted an Ancient Coin, Haldor sells Nord weapon and armor moulds for Ancient Coins, and at the Runeforge you can trade spare moulds for the one you need.
* Crafting filter under the crafting window (part of TherzieLibrary, options in Therzie.Library.cfg).
* Quivers and throwing belts: the tooltip compares with the one you wear (slots, arrow save, weight reduction).
* With Monstrum installed, recipes ask for Monstrum trophies and materials at quality 3 and 4, a few weapons per biome use a Monstrum creature material (pelts, leather, tusks, fins, fangs, Frostmaw Scale and Frozen Bones) in place of a vanilla one, and the Eikthyr, Elder and Bonemass weapons ask for the Asmodeus, Svalt and Vrykolathas trophy. Without Monstrum the vanilla items stay. Option `1 - General / Monstrum items in recipes` (Auto / On / Off).
* New option `1 - General / Recipe configs` (Auto / On / Off): with WackysDatabase installed (Auto) Warfare's per-item recipe settings are off so the recipe mod manages them. Off removes every per-item section from the config file.

**World**
* New mineable veins and materials: crystal, dark crystal, glacier and volcanic crystal veins and the washed-up leviathan shell.
* Runebound elites: tougher foes that earn you a rune, announced with a message and a map marker when they appear.
* Trees need the right axe for their biome: Ashlands trees tool tier 5, Deep North trees tier 6. The Mistlands axes and the vanilla Jotun Bane and Skullsplittur are tier 5.
* Console command `warfare` (from TherzieLibrary): `help`, `check`, `world status`, `world add [biomes] [force] [start]` (places the Warfare veins in areas explored before they existed; without `start` it only shows what it would do), `reload` (reloads the YAML config files) and `version`. `warfare_veins [biomes] [force]` places the veins right away. Player bases are skipped unless you add `force`. On a dedicated server, run world commands as admin.

**Config and translations**
* Server synced config, drawers per category and biome (1 - General to 9 - Items), and per tier YAML files in `BepInEx/config/Therzie/Warfare`.
* Translations in 16 languages (English included); new: Japanese, Traditional Chinese and Turkish (AI translated, using the official Valheim terms; corrections are welcome on the Therzie Discord). English template for every Warfare text in `config/TherzieTranslations/Warfare`.
* Changes to vanilla items are listed in the README.

**Compatibility**
* Monstrum 1.7.0 and Monstrum 2.0, Armory.
* Epic Loot, Jewelcrafting and Path of Valheiman take priority: Runeforge infusions that duplicate one of their effects are inactive while that mod is loaded, and resonance and essence combos are off. Options `6 - Compat / Defer to Epic Loot`, `Defer to Jewelcrafting`, `Defer to Path of Valheiman`.
* Path of Valheiman (API 1.11 or newer): Warfare items get the item level of their tier and boss weapons stay out of its random drops. Scythes use its Polearms skill, throwing axes Axes, javelins and lances Spears. The Ancient Coin Exchange tabs at Haldor sit next to its store tabs.
* Melange: tooltips and stack counts stay readable with its larger text.
* Mac and native Linux (Vulkan): materials and effects no longer turn pink.
* Long item tooltips get a scroll view instead of running off screen.

**Removed**
* Pickaxes (Silver Pickaxe, Flametal Enchanted Pickaxe), except the new Obsidian Silver Pickaxe for Pristine Crystal veins.
* The old runes, gems and materials: the 11 runes (Algiz, Ber, Dagaz, Eihwaz, Fehu, Jara, Mannaz, Othala, Perth, Raidho, Thurisaz), the 6 gems (Amethyst, Diamond, Emerald, Onyx, Sapphire, Topaz), Ancient Scroll, Essence of Freyja, Goblin Scraps, Black Dye, Venomous Fang and Ancient Artifact.
* Weapons and shields: Blackmetal Scimitar, Blackmetal Scimitar Swords, Knifewrench, Trollbone Battlehammer, Trollbone Bow, Warfare's Demolisher and Stagbreaker, Heartrender, Obsidian War Pike, Buckshot, Emerald and Amethyst Crystal Battleaxe, Bronze and Iron Spiked Cudgel, Crude Crossbow, Blood Drinker, Doombringer, Blackmetal Daggers, Giant Club (now one Greatclub per tier), Viper (Asmodeus now drops Monstrum's Viper Fangs), the dual-wield Blood Thirster (Vrykolathas now drops Monstrum's Blood Thirster scythe), Bronze Tower Shield, Carapace Scale Dome, Barnacle Shield, Chitin Buckler, Chitin Tower Shield and Silver Buckler.
* Antler Bolt, Poison Bolt, and the Medium lingering stamina mead with its mead base.

**Loading an old Warfare world**
* Removed items disappear from inventories, chests and item stands.
* Throwing axes no longer stack: a stack of throwing axes keeps one axe, the others are lost.
* The 1.9.x Black Forge extensions (Black anvil and Eitr-infused sharpening stone) disappear, so the Black Forge drops back to level 1. Build the Dwarven Eitr Anvil and Dwarven Eitr Grinder to raise it again.
