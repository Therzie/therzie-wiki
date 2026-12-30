---
title: Console commands
description: The console commands of Monstrum 2.0, what they do and which need devcommands.
---

:::note[Early Access]
This page describes Monstrum 2.0 Early Access.
:::

Press F5 to open the console. If it does not open, add `-console` to the launch options of Valheim.

## monstrum

TherzieLibrary gives Monstrum the command `monstrum`. It needs no devcommands. The full description is on [TherzieLibrary, Console commands](../../library/console-commands/).

| Type this | What it does |
|---|---|
| `monstrum help` | Lists the subcommands. |
| `monstrum check` | Checks the installation and changes nothing. The report is written to `BepInEx/TherzieCheck.txt`. |
| `monstrum version` | Shows the version of the library and of Monstrum. |
| `monstrum world status` | Shows how many arenas and vegvisirs are in the world, how many are missing and which are outdated. |
| `monstrum world add start` | Saves the world, then places the missing locations in explored areas. |
| `monstrum world reset outdated start` | Rebuilds outdated arenas at the same spot. |

Without `start` the `world` commands only show what they would do.

## monstrum_locations

`monstrum_locations [force] [names]`

Places the missing Monstrum arenas and vegvisirs, also in areas that are already explored. It saves the world first and runs right away. It is short for `monstrum world add [names] [force] start`.

- With no names it handles all eight [locations](../locations/). For Runehorn's arena it first chooses the spots itself.
- Give one or more location names to place only those, for example `monstrum_locations AltarRunehorn_TW Vegvisir_location_Runehorn_TW`.
- Player bases are skipped unless you add `force`.

It runs on the server: in single player, as the host, or as an admin of a dedicated server from your own console. It needs no devcommands.

## Runehorn commands

| Command | What it does | Needs devcommands |
|---|---|---|
| `runehorn_spots [pins]` | Counts where Runehorn's arena fits in this world. With `pins` the spots are marked on your map. The pins are not saved. | No |
| `runehorn_add [force]` | Places the Runehorn arenas and vegvisirs an existing world is missing, also in explored areas. Saves the world first. `force` includes player bases. | Yes |
| `runehorn_place` | Builds Runehorn's arena in the area you stand in, at its centre, explored or not. Host or single player. | Yes |
| `runehorn_goto` | Teleports you to the nearest Runehorn arena of this world. | Yes |
| `runehorn_vegvisir` | Teleports you to the nearest Runehorn vegvisir of this world. | Yes |

`runehorn_add` does for Runehorn what `monstrum_locations` does for all four bosses. The commands marked Yes are cheats: type `devcommands` first, as for the game's own cheat commands.

## Spawning with devcommands

With devcommands on, the game's own `spawn` command spawns any Monstrum creature or item by its prefab name, for example `spawn BossRunehorn_TW` or `spawn LanceStorm_TW`.

| Kind | Prefab names |
|---|---|
| Mini-bosses | `BossAsmodeus_TW`, `BossSvalt_TW`, `BossVrykolathas_TW`, `BossRunehorn_TW` |
| Creatures | `Fox_TW`, `Razorback_TW`, `BlackBear_TW`, `RottingElk_TW`, `Rotmaw_TW`, `GrizzlyBear_TW`, `ObsidianGolem_TW`, `Prowler_TW`, `Shark_TW`, `Thornbloom_TW`, `Mistskitter_TW`, `BearDeepNorth_TW`, `FrostmawSerpent_TW` |
| Cubs | `FoxCub_TW`, `RazorbackPiggy_TW`, `BlackBearCub_TW`, `GrizzlyBearCub_TW`, `ProwlerCub_TW`, `BearDeepNorthCub_TW` |
| Svält's guardians | `BloodRitualShaman_TW`, `BloodRitualBrute_TW` |
| Boss weapons | `DualKnifeViper_TW`, `DualAxeDemonic_TW`, `ScytheBloodthirst_TW`, `LanceStorm_TW` |
| Locations | `AltarAsmodeus_TW`, `AltarSvalt_TW`, `AltarVrykolathas_TW`, `AltarRunehorn_TW` and `Vegvisir_location_<Boss>_TW` |
