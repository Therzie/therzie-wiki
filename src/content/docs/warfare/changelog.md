---
title: Warfare changelog
description: Every Warfare release and Early Access patch, newest first.
---

Every Warfare release, newest first. The same text ships as CHANGELOG.md with the mod.

:::note
Upgrading from 1.9.x: your old Therzie.Warfare.cfg is backed up as Therzie.Warfare.cfg.1.9.bak and a fresh 2.0 config is written on the first start.
:::

## Early Access patch 7.10 (2026-12-19)

* Dual swords: Blade Ward. The wind-up of the spin secondary (0.20 to 0.45 s) parries blockable melee hits from the front like a perfect block; the attacker staggers when it would on a vanilla block.
* Dual swords: Tempo. Sword Dance swings that hit build up to 4 Tempo charges (4 s); the second hit of the spin gets +10 % damage per charge (max +40 %).
* Dual axes: Berserker Leap and Bloodrush. The leap deals up to 30 % more damage as your health drops from 70 % to 30 %, and gives back 5 stamina per creature hit (max 15 per leap).
* Dual maces: Concussion. The 3rd hit on the same creature within 3 s dazes it for 3 s (its attacks play at 85 % speed).
* Dual knives: Shadowstab is now on Dwarven, Flametal, Nord and the Viper; Crystal and Blackmetal dual knives are back on the leap.
* Shadowstab charges 15 % faster (full charge 2.17 s, was 2.5 s). While it is on cooldown the secondary does nothing, also a quick tap no longer leaps.
* Bastard swords: the full charge of the secondary was too strong. Full charge now x1.35 damage (was x1.6), x1.25 knockback (was x2), x1.15 stagger (was x1.5), and holding a full charge costs 0.5 stamina per second (was 0.3).
* Throwing weapons: when an enemy you aim at stands in melee range, the right mouse button blocks as normal instead of zooming.
* Capes no longer shake while a charge attack is held.
* Scythes: a stagger during the spin charge (for example a Tick bite) now breaks the charge instead of freezing the player.
* Wizardry 2.0: no more warning and Harmony error on start about the gem compatibility.

## Early Access patch 7.9 (2026-12-16)

* Knives and dual knives keep up in the late game: the last hit of the main attack chain deals x2 (was x1), like every other one-handed weapon, and damage per upgrade level is 2/2 slash and pierce (was 1/1). Nord knives stay 5/5.
* Knives and dual knives: Flank. Hits from behind deal +25 % damage, also against alert enemies and bosses (the vanilla sneak attack bonus is unchanged). Not on vanilla knives. The weapon tooltip shows the Flank bonus.
* Dual knives: the leap secondary now hits everything within 2 m of where you land, x2.5 per enemy (was x3 on one target).
* Dual knives from Crystal up (Crystal, Blackmetal, Dwarven, Flametal, Nord) and the Viper: new Shadowstab secondary. The earlier tiers keep the leap. Hold the secondary to charge: a ring on the ground shows where you will land, further the longer you hold (9.5 m at Crystal up to 13 m at Nord, 6 m on the Viper, 2.5 s for a full charge, faster with Knives skill). On release you vanish in smoke, appear in smoke at the ring and strike. When an enemy stands at the ring you land behind it. The Viper strikes with a snake hiss and bite. Costs about three times the main attack stamina, then Shadowstab recovers for 8 s (a tap still leaps). You cannot turn while charging and striking; a full charge glows in both hands and trembles, also for other players.
* Dual knives and armor: an assassin is not a tank, medium armor is the sweet spot. Above 80 % of the heavy armor set of the knives' biome (for example 48 armor for Iron, 106 for Flametal knives) the Shadowstab and the leap deal less damage and reach less far, down to x0.6 in a full heavy set at max quality. The Shadowstab ring shows the shorter reach, and the dual knife tooltip shows the armor limit, your armor and the strength of the secondary attack.
* Shadowstab: the landing ring floats above the snow in the Mountains and the Deep North, like the Arrow Rain circle.
* Shadowstab: after landing the camera turns with you, so behind an enemy you look straight at it and can keep attacking.
* New option `2 - Gameplay / Dual knife secondary` (server synced, no restart): PerTier (default), ShadowstabAll (every dual knife) or LeapAll (every dual knife only leaps).
* Dual knives: six new Rune Forge infusions built on the Shadowstab, only for dual knives that have it. Death Mark (Blood): the Shadowstab strike marks its targets for 6 s, Flank on a marked target +36 % instead of +25 %. Umbral Haste (Hunter): Shadowstab recovers in 6 s. Smoke Veil (Guardian): for 2 s after landing you take 16 % less damage (within the damage reduction cap) and cannot be staggered. Pounce (Fury): the leap hits within 3 m, each enemy hit gives Frenzy (+5 % attack speed for 5 s, up to 3) and hitting 2 or more makes the next Shadowstab within 5 s cost 50 % less stamina. Fade (Craft): a kill with the Shadowstab strike, or within 1.5 s after landing, makes Shadowstab ready in 2 s (once every 6 s). Eitr Shroud (Arcane): half of the Shadowstab stamina is paid with eitr. Values at level III.
* Translations: the new Shadowstab and dual knife infusion texts in all 12 languages (AI translated, corrections welcome on the Therzie Discord).

## Early Access patch 7.8 (2026-12-15)

* Bastard Swords: while winding up and charging the secondary you no longer turn at all, and the slash goes off in the direction of your crosshair when you release.
* Dwarven Scythe: the lightning sparks stay on the blade while the spin is charged (they floated off to the side).

## Early Access patch 7.7 (2026-12-14)

* Translations: the quiver/belt hints, Runebound, Rune Forge, Volcanic Crystal Vein and the Scythes/Throwing skill names no longer overwrite their translation with English.
* Sledge of Bonemass: the poison splash throws small stones instead of flat grey squares.
* Multiplayer: 14 networked Warfare effects and sounds (Dvergr lightning cones, chain lightning, scythe and battlehammer sounds, arbalest shot, forge sounds and more) are now registered, so other players see and hear them and their logs no longer fill with "missing prefab" errors. Thanks to Catharis for the report.
* Claymores and Bastard Swords: main attack slashes deal full damage to every target, like the vanilla greatswords (damage was shared as soon as a swing hit more than one thing).
* Bastard Swords: the secondary attack now also hits enemies standing right against you (its hit area started 1 m in front of you).
* Bastard Swords: the secondary attack is now a charge-up. Hold it to raise the sword further back over your shoulder; the slash comes down faster and harder the longer you charged (damage x0.8 on a quick release up to x1.6 at full charge, 1.5 s, plus more knockback, stagger, bigger effects and a stronger camera shake). At full charge it stays raised while stamina drains, until you let go or run out. More enemies in the hit area share the damage, like the scythe spin. Settings under 2 - Gameplay.
* Scythe spin: a full charge no longer releases by itself. It stays coiled while stamina drains, until you let go or run out.
* Bastard and scythe: a held charge breathes and trembles a little instead of standing frozen, also for other players.
* Bastard Swords: five new Rune Forge infusions built on the charged secondary, only for Bastard Swords. Gale Wave (Fury): a slash charged 75 % or more sends a second wave 5 m further for 25 % of its damage. Tempered Release (Craft): release within 0.3 s of full charge for 20 % more damage and 40 % of the stamina back. Wide Arc (Hunter): a fully charged slash hits 0.5 m wider. Crimson Arc (Blood): each enemy hit heals 1.5 % max health (up to 4). Iron Brace (Guardian): while holding the charge you take 20 % less damage, cannot be staggered, and each hit adds 15 % charge. Its damage cut counts toward the shared 25 % damage reduction cap of all infusions. Values grow with the infusion level and Skuld's Wager.
* Translations: all 12 languages are up to date again (AI translated, corrections welcome on the Therzie Discord): scythe and Bastard infusions, scythe gem and essence effects, Skuld's Wager, the scythes, the Nord Scythe cast and mould, and the compare tooltips. The scythe names and description, the Nord Scythe cast and mould and a grappling hook message can now be translated at all.
* Translations: station, vein, Fletcher Table, Black Forge, Archery Target and Crowned texts were overwritten with English after the language file loaded. They now show their translation.
* Bastard and scythe: pausing the game (Esc) while holding a charge no longer keeps twisting the upper body until you let go.
* Rune Forge: on a slope the ground is now levelled all the way to the edge of the stone base (about 1 m past it), so the rim no longer sticks out above the ground. Flat ground is still left alone.
* Rune Forge: new icon in the build menu that shows the current forge (tree, statues, banners).

## Early Access patch 7.6 (2026-12-13)

* Skuld's Wager: a new optional catalyst for Rune Forge infusions, made from Meadows to Plains trophies. Put it in the new Wager slot of the Rune Forge: the infusion can fail, or come out Empowered (+10 %) or Exalted (+20 %), rolled when the infusion completes. Several Wagers can go on one infusion (left click +1, right click -1); each one lowers the fail chance, and the stats block shows the chances. A re-roll costs only a Wager. Settings under 5 - Balance.
* Skuld's Wager also works on the scythe infusions, and the Rune Forge guide has a step for it.
* Rune icons for the six scythe infusions.
* Throwing weapons stuck in something now fall down when it is destroyed.
* Nord Scythe: made through cast, mould and Frost Foundry like the other Nord weapons. Its wood gets its own stain per gem and essence.
* Scythe spin: holding the charge uses stamina, and attack speed infusions speed up the spin.
* Scythes now share the systems of the other Warfare weapons: upgrade glow, adrenaline, tier scaling and crystal colours, without double procs. The Bone Scythe plays the skeleton hit sound like the other Bone weapons.
* Scythe spin in multiplayer: other players now see your charge, glow, trail and slide in sync, instead of the spin playing on while you are still charging.
* Fists: the Blackmetal, Carapace and Flametal fists deal slash instead of blunt (same total damage; Flametal 104, +4 per level).
* Greatclubs: smoother main chain and secondary. Less jitter in the arms, feet stay planted instead of sliding or sinking into the ground, and each chain attack starts exactly where the previous one hands over, so the three strikes flow into each other. The feet no longer twist sideways during the attacks: the game's foot placement now follows the animation, and on the third strike the back foot pivots along with the hips, also in the recovery step. Timing, damage and hit frames are unchanged.
* Greatclubs: secondary attack (Stormslag) damage x2.2 -> x2.0, so it no longer beats the main chain on damage per stamina. Knockback unchanged.
* Chitin weapons cost 25 % more Chitin to craft and upgrade (Chitin Scythe 21, +5 per level), now that Chitin is easier to find.
* Scythe pull: the camera shake on a charged hook pull works again (no more "pull effect fx_hit_camshake not found" warning in the log).

## Early Access patch 7.5 (2026-12-12)

* Warpikes: the secondary hits all around you again (360 degrees, 2 m around the player). Since an earlier balance change it mostly hit in front of you.
* Crossbow sight, bow zoom and Eagle Eye: fixed the frame rate drop of a few seconds when zooming in and out. The zoom now moves in three quick steps instead of creeping over about 75 frames, which made performance mods with merged buildings or their own shadow rendering (such as World Performance and Wire's Shadows) redo their work on every frame. While zoomed, distant objects keep the detail level they had before zooming.
* Scythes in multiplayer: other players now see your scythe attacks with the scythe animations instead of the battleaxe animations.

## Early Access patch 7.4 (2026-12-08)

* Scythes and the Vrykolathas scythe: fixed frame drops on every swing (worst with VNEI installed). The gem color of the weapon trail is now looked up directly instead of searching all loaded mods on every swing.
* Carapace Scythe: removed the electric sparks it wrongly had. Only the Dwarven Scythe has lightning sparks.
* Scythes with Iolite: the Storm Ring of a fully charged spin is now a closing ring of electric sparks with lightning bolts striking the ground, instead of a plain blue circle. Damage and timing are unchanged.

## Early Access patch 7.3 (2026-12-07)

* Path of Valheiman: with Path of Valheiman installed, throwing axes use the Axes skill and javelins the Spears skill instead of the Throwing skill, so its gems and effects work on them. Your Throwing skill level is kept. Throwing belts, the javelin quiver and the crafting filter keep treating them as throwing weapons.
* Path of Valheiman: with Path of Valheiman installed, lances use the Spears skill instead of the Polearms skill and are their own weapon type that takes the spear gems and bonuses. They stay under Polearms in the crafting filter.
* Quivers and throwing belts: the weight of their contents now counts in the inventory weight the same way everywhere (weight display, encumbered and auto pickup).
* Charged throws: less smoke right at the player. The smoke trail starts after 1.5 m and is at full strength from 5 m, so you can see your character while throwing.

## Early Access patch 7.2 (2026-12-07)

* Dwarven Scythe: new, heavier head. A dark steel head block with stepped bronze bands, eitr gems in bronze settings and a rune line, a stepped crown with a steel point and a heavier back beak. The blade is wider and thicker on the same line, with a spine rail and a rune line running along it. The neck has riveted bronze langets, a rune band with eitr inlays and a leather wrap. New icon.
* Bone Scythe: the feathers are real feathers now and sway in the wind while you carry the scythe (in the hand and on the back); before they were solid cards.
* Scythes on the back: the scythe is turned around the snath, so the blade now hangs out over the right shoulder.
* Flametal Fists: new secondary. Hold to kneel and charge while the claws start to glow and smoke, release to dash forward through every creature in your path and finish with a cross slash and a fire X. The longer you charge, the farther and faster the dash and the harder it hits (x1.4 to x2.5 per target, about 51 stamina at full charge).
* Path of Valheiman: with Path of Valheiman installed, the scythes use the Polearms skill instead of the Scythes skill. Your Scythes skill level is kept.

## Early Access patch 7.1 (2026-12-07)

* Scythe recipes now show up in the crafting menu once you know their crafting materials. Before, a scythe recipe stayed hidden until you had owned the trophies it needs for its quality 3 and 4 upgrades.
* Scythe crafting and upgrade costs are as intended: every material cost 1 more than listed, and materials only meant for crafting also cost 1 per upgrade.
* The recipe config of every scythe (8 - Weapons | <biome> | <name> Scythe) is in the config file from the first start, no longer only after loading a world.

## Early Access patch 7 (2026-12-07)

* New weapon class: Scythes. 11 two-handed scythes from Bone to Nord (Bone, Bronze, Chitin, Iron, Silver, Crystal, Blackmetal, Carapace, Dwarven, Flametal, Nord) with their own Scythes skill: a long sweeping three-hit combo, a charged spin on the secondary (hold to charge) and a timed parry that pays off more than holding block.
* Death Toll: every primary scythe hit leaves a Death Toll on the target (up to 3, the third combo hit leaves 2, they fade after 8 s). The charged spin reaps them for 8 % extra spin damage per toll, with a burst of blood on the target.
* Scythe balance: a scythe starts a bit weaker than the battleaxe of its tier but grows more with every upgrade, cuts instead of smashes (lighter stagger) and rewards the timed parry.
* Scythe recipes per tier, with Monstrum trophies and materials at quality 3 and 4 (a vanilla material of the same biome stands in without Monstrum) and the Forge of Potentials idol of the tier beyond quality 4.
* 18 new Rune Forge effects for scythes (gems, essences and infusions) built around Death Toll and the spin.
* Scythes harvest like the vanilla Scythe: sweeps reap ripe crops in front of you, the spin reaps the whole circle and swirls the harvest straight into your inventory.
* Crafting filter: new Scythes category.
* Path of Valheiman: scythes are their own weapon type there, and the Monstrum mini-boss weapons stay out of its random drops.
* Monstrum's Blood Thirster rests on your back like the tier scythes.
* Config file reorganised into drawers per category and biome (1 - General to 9 - Items, weapons under 8 - Weapons per biome). Settings you changed move along automatically, untouched settings follow the new defaults and old sections are cleaned up: no need to delete your config after an update anymore.

## Early Access patch 6 (2026-12-06)

* Obsidian Silver Pickaxe: it now digs terrain like any other pickaxe (it could only mine the crystal veins).
* `warfare_veins` is easier to use: `warfare_veins` fills every explored biome, `warfare_veins mountain` (or `mistlands`, `ashlands`, `deepnorth`, `blackforest`, `swamp`, several at once is fine) fills only that biome. No prefab names and no Upgrade World needed; the config descriptions now point to this command.
* `warfare_veins` runs much faster and no longer loses veins that landed next to a rock or tree.
* Dark Crystal veins: a Mistlands area that rolls a vein now nearly always gets it (about 12 % of the areas instead of 4 %; the config chance is still 15 %). Run `warfare_veins mistlands` to add the extra veins to explored Mistlands.

## Early Access patch 5 (2026-12-06)

* Flametal Atgeir: hits play the atgeir hit sound again.
* Flametal Battlehammer: the double spin secondary no longer has the fire explosion (it went off behind you); the second spin kicks up a dust cloud around you instead.
* Greatclubs: the legs no longer stretch toward the ground when the secondary is used in the air after a jump.
* Rune Forge: the Deep North essences are crafted directly at the Rune Forge (Runes tab, Runes / Essences switch), no Frost Foundry step. Unhardened casts you still hold can be finished at the Frost Foundry as before.
* Rune Forge: a guide behind the new ? button walks you through the window step by step with Hugin and Munin, in all 13 languages.
* Rune Forge: short hover texts no longer sit in a wide empty bar.

## 2.0.0

* Full rebuild of Warfare: all weapons redesigned and rebalanced over 12 tiers, Flint to Nord.
* New weapon families per tier, new attacks and secondaries, tier based stamina.
* Boss weapons drop from the vanilla bosses.
* Fletcher Table, Black Forge extensions, Rune Forge and Eitr Infusion table.
* Crafting filter under the crafting window.
* New crystal veins and materials.
* New admin console command `warfare_veins [biomes] [force]`: places the Warfare veins (crystal, dark crystal, glacier, volcanic crystal and the washed-up leviathan shell) in areas that were explored before they existed, so existing worlds get them too. Each area gets the same vein it would get in a new world, running it again adds nothing, and player bases are skipped unless you add `force`. On a dedicated server, run it as admin from the in-game console.
* Server synced config and per tier YAML config files in BepInEx/config/Therzie/Warfare.
* Monstrum and Armory keep working: the Warfare materials they use are still provided under the same names. Retired: Venomous Fang, Blood Drinker (ScytheVampiric_TW).
* Removed: Warfare - Fire And Ice references, old affix and rune items, pickaxes (except the Obsidian Silver Pickaxe) and several 1.9.x items that were replaced in the rebuild.
* English translation template for all Warfare 2.0 texts in config/TherzieTranslations/Warfare.
* Mac and native Linux (Vulkan): Warfare materials and effects no longer turn pink, and Valheim-named effects of other mods (Armory, Wizardry, Monstrum) are fixed too. Wizardry 1.2.3 with Monstrum no longer throws an error on spawn about the removed legacy gems; those rings and circlets keep their normal materials.
* Vanilla balance pass: tool tiers of axes follow vanilla, greatclub block and parry, sledge and greatclub chains, dual weapons cost more stamina, fist secondaries, lance and battleaxe stagger, durability as vanilla.
* New option: fists can use the vanilla kick as their secondary.
* Changes to vanilla items are listed in the README.
* Epic Loot and Jewelcrafting compatibility: Rune Forge infusions that duplicate one of their effects are inactive while that mod is loaded (43 with Epic Loot, 27 with Jewelcrafting), resonance and essence combos are off next to either mod. Config `6 - Compat / Defer to Epic Loot` and `Defer to Jewelcrafting`.
* Path of Valheiman compatibility: 53 Rune Forge infusions that duplicate one of its effects are inactive while it is loaded, resonance and essence combos are off (option `6 - Compat / Defer to Path of Valheiman`, default On). With its API 1.11 or newer, Warfare items also get the item level of their tier, boss weapons stay out of its random drops, and dual weapons, throwing axes and javelins become their own weapon types. The Ancient Coin Exchange tabs at Haldor sit next to its store tabs instead of on top of them.
* Boss weapons can be upgraded and repaired (own biome materials and station, Forge of Potentials idol of their tier above quality 4). New option `Loot / Boss weapons craftable` (default Off).
* Renamed infusions that shared a name with Epic Loot or Jewelcrafting effects: Eagle's Reach, Onslaught, Swift Hurl, Stand Fast, Last Stand.
* Ancient Coin Exchange: once you have looted an Ancient Coin, Haldor sells a rotating stock of Nord weapon and armor moulds for Ancient Coins (Moulds tab, or [Shift+E] on Haldor). At the Rune Forge (Moulds tab) you can trade 2 spare moulds of one kind plus 50 Ancient Coins for a mould of your choice. Nord moulds are rarer in Deep North loot and no longer appear in the village barrels.
* Deep North creatures (Frozen Souls, Snowmauler, Hexen behaviour, Deep North spawn changes) and the Monstrum mini-boss weapons are now part of Monstrum 1.7.0, which ships together with Warfare 2.0. The Runebound Deep North pack now brings two Krigen and a Hexen.
* Infusion balance: Second Wind heals 12.5 / 16 / 20 % (now on utility items and shields, no longer on quivers and throwing belts), Blood Debt cooldown 12 s, Spite 9 s, Hunter's Mark 9 s, Adrenaline 3 / 3.5 / 5 % stamina (x1.5 on two handed and dual), Blood Pact 4 / 7 / 10 % less damage taken and 6 / 9 / 12 % damage, Lifebond 2 / 3 / 4 %, Fletcher's Kit every 90 / 75 / 60 s (level III added). Windstep also on throwing belts; Madness also on bows, crossbows and throwing weapons (two thirds of its melee strength).
* New infusions: every pickaxe can now be infused with Enduring (lasts 25 / 50 / 75 % longer), Prospector (10 / 15 / 20 % chance for extra loot from rocks and ore) or Runebreaker (mines 5 / 7.5 / 10 % faster, spends eitr for 10 / 20 / 30 % more pickaxe damage). Eitr Throwing for throwing belts: above half eitr each throw costs 3 eitr, flies 20 / 24 / 28 % faster and deals 5 / 6 / 7 % more damage.
* New option `1 - General / Recipe configs` (Auto / On / Off): with WackysDatabase installed (Auto), Warfare's per-item recipe settings are off so the recipe mod manages the recipes. Off turns off every per-item setting (recipe, drops and trader) and removes those sections from the config file: a much smaller config and a faster start.
* Throwing axes and javelins: main attack chain where every step carries you forward with the feet planted, ending cleanly in the idle stance. Javelins keep their own spear stance.
* Dual maces: Leap Slam secondary, a high leap forward that drives both maces into the ground at once (hit-stop, dust shockwave, debris, camera shake), followed by the tremor and the slow.
* Claymores and vanilla greatswords swing faster: primary attack +5 %, secondary +7.5 %.
* Dual swords: the same extra close-range hit checks as vanilla dual axes, spin secondary reaches 2.2 m.
* Gem sockets: items without a gem socket point to the `Vanilla gem weapon recipes` setting for the vanilla Black Forge gem weapons.
* Runebound elites: a message and a map pin tell you when your Runebound foe appears (and a hint when your rune timer is full); they spawn closer (50 m); new hosts Seeker Soldier and Asksvin; Deep North elites (Krigen with two Krigen and a Hexen, level III runes); Mistlands elites are tougher; players nearby see who earns the rune.
* Runebound elites: the map marks a fresh elite like a raid (red area circle and the raid icon); hosts without their own glow map (Asksvin) no longer glow as one flat pink/orange body.
* Battlehammers: the double spin secondary only knocks back on the second spin; the first spin deals 0.8x and the second 1.2x of the secondary damage (same total).
* Crystal Claymore: the crystal burst plays on the hit of the secondary instead of at its start.
* Quivers and throwing belts: the tooltip compares with the one you wear (worn -> hovered for slots, arrow save and lighter contents; green is better, red is worse), the slot count is highlighted and belts show their weight reduction. Slots, arrow save and weight reduction rebalanced per tier, Bronze to Nord.
* Grappling Hook: does not attach inside the Ashlands fortress ("Can't grapple that").
* Long item tooltips get a scroll view (mouse wheel or right stick) instead of running off screen, and a tooltip taller than the screen no longer shakes.
* Melange compatibility: tooltips stay stable with Melange's larger text, and stack counts stay readable on light icons (Pristine Crystal, Glacier Crystal, Crystal).
* Infusion tooltips: shorter, clearer wording in all 13 languages.
* Javelins: new icons for every tier.
* Dual maces: the Leap Slam push-off shows dust only.
* Battleaxes: new Running Leap secondary animation with a heavier blade impact (ground dust, rock debris and the battleaxe hit sound) and dust at the take-off; the feet stay planted when it ends in the idle stance.
* Trees need the right axe for their biome: Ashlands trees tool tier 5, Deep North trees tier 6. The Mistlands axes and the vanilla Jotun Bane and Skullsplittur are raised to tier 5.
* Obsidian Silver Pickaxe: Pristine Crystal veins no longer count as too hard once a piece has broken off.
* Rotten Pelt, Troll Bone, Lox Bone, Prowler Fang, Razorback Leather, Razorback Tusk and Black Jute: the ground sparkle is the normal yellow one again instead of purple.
* Fletcher Table: bows, greatbows and crossbows from Mistlands to Nord are crafted, upgraded and repaired at the Black Forge again (their arrows and bolts stay at the Fletcher Table). The other bows and crossbows need Fletcher Table level 2 at most, so every ranged weapon can reach quality 4.
* The vanilla Mistwalker, Skoll and Hati, Spinesnap and Arbalest and the Lightning Bolt use Yggdrasil wood instead of regular wood.
* Rune Forge: runes can be crafted again when you have all materials (the craft button stayed grey).
* Rune Forge: the intro texts of the Runes, Power, Moulds, Storage and Codex pages no longer run into the header below in longer languages, and the Power tab label is shorter.
