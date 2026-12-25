---
title: Console commands
description: How to use the TherzieLibrary console commands to check your installation and fix your world.
---

TherzieLibrary gives every Therzie mod one console command with the same name as the mod, plus `therzie` for all of them at once. You do not need devcommands.

## Opening the console

1. Press F5. If the console does not open, add `-console` to the launch options of Valheim.
2. Type a command and press Enter. The Tab key completes the subcommands.

Commands that change the world work in single player, for the host of a game, and for admins on a dedicated server (listed in `adminlist.txt`). On a dedicated server you type them in your own console; the server does the work and sends the result back.

## The commands

| Command | For |
|---|---|
| `therzie` | Every Therzie mod you have installed |
| `warfare` | Warfare |
| `monstrum` | Monstrum |
| `wizardry` | Wizardry |
| `armory` | Armory |

Each command has these subcommands:

| Subcommand | What it does |
|---|---|
| `help` | Lists the subcommands. Typing the command alone does the same. |
| `check` | Checks the installation and changes nothing (see below). |
| `version` | Shows the version of the library and of the mod. |
| `world` | Shows or fixes what the mod places in the world (see below). |

Warfare also has `warfare reload`: it reloads the Warfare YAML config files without restarting.

## check: find what is wrong

`therzie check` checks every Therzie mod, `warfare check` (and the others) only that mod and the library. It looks at:

- **Installation**: which Therzie mods and versions are loaded, a Therzie DLL that is in your plugins twice or did not load, and missing or too old dependencies.
- **Content** (in a world): items, pieces and recipes of the mod, missing icons and missing texts in your language.
- **World** (single player, host or server): missing or outdated locations and veins.
- **Server** (when you joined one): whether you are connected, admin, and whether your config and version match the server.
- **Player**: the Scythes and Throwing skills.

Every line says OK, INFO, WARN or FAIL, and a WARN or FAIL line names the command that fixes it. The console shows a summary; the full report is written to `BepInEx/TherzieCheck.txt`. When you ask for help on Discord, send that file.

## world: fix an existing world

Valheim only places locations, veins and plants while an area is generated, the first time someone comes near it. Areas you explored before installing or updating a mod do not get the new things. The `world` subcommand places them.

| Command | What it handles |
|---|---|
| `therzie world` | Everything below in one go |
| `monstrum world` | The boss altars and vegvisirs ([Monstrum locations](../../monstrum/locations/)) |
| `warfare world` | The Warfare veins ([Veins in an Existing World](../../warfare/world-commands/)) |
| `wizardry world` | The wild mushrooms (Witcheye, Deathcap, Wizardbutter, Devilstongue) |
| `armory world` | The Dark Crystal veins Armory needs |

| Type this | What it does |
|---|---|
| `monstrum world status` | Shows how many are in the world, how many are missing and which are outdated. Changes nothing. |
| `monstrum world add` | Shows what it would place. Changes nothing. |
| `monstrum world add start` | Saves the world first, then places what is missing in explored areas. |
| `monstrum world reset outdated start` | Rebuilds outdated locations at the same spot (Monstrum and `therzie`). |
| `wizardry world reset start` | Replaces the wild mushrooms with the current settings. Planted ones stay. |

Works the same with each command in the table above. The rules:

- **Without `start` nothing changes.** You first see what would happen; add `start` to do it. With `start` the world is saved first.
- **Names or biomes narrow it down**: `monstrum world add AltarSvalt_TW start`, `warfare world add mountain start`.
- **Player bases are skipped.** Areas with player buildings or a tombstone, and the areas next to them, are left alone. Add `force` to include them. With `reset`, `force` removes the player buildings inside that location.
- Players, tamed creatures, tombstones and dropped items always stay.
- Running a command again adds nothing new, so it is safe to repeat.

Make a backup of your world before you use `start`, certainly with `force`.

## Older command names

These still work:

| Old command | Same as |
|---|---|
| `therzie_world ...` | `therzie world ...` |
| `monstrum_locations [force] [names]` | `monstrum world add [names] [force] start` |
| `warfare_veins [biomes] [force]` | `warfare world add [biomes] [force] start` |
| `warfare_reload` | `warfare reload` |

With Monstrum 1.7 and the Upgrade World mod installed, `monstrum` stays the command of Monstrum 1.7 itself. Use `therzie check` and `therzie world` there instead.
