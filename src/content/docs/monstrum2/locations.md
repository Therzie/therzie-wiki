---
title: Locations
description: The boss arenas and vegvisirs of Monstrum 2.0, how the world places them and how to add them to an existing world.
---

:::note[Early Access]
This page describes Monstrum 2.0 Early Access. The locations of Monstrum 1.7 are on [Monstrum locations](../../monstrum/locations/).
:::

Monstrum 2.0 adds eight locations to the world: an arena for each of its four mini-bosses, and a vegvisir for each arena that leads you to it. The three arenas of 1.7 are rebuilt, and Runehorn's arena and vegvisir are new.

## Boss arenas

| Location | Boss | Biome | Per world | Distance between two | Summon with |
|---|---|---|---|---|---|
| `AltarAsmodeus_TW` | [Asmodeus](../asmodeus/) | Meadows | 10 | 2000 m | Neck Trophy x2 |
| `AltarSvalt_TW` | [Svält](../svalt/) | Black Forest | 15 | 1500 m | Greydwarf Shaman Trophy x2 |
| `AltarVrykolathas_TW` | [Vrykolathas](../vrykolathas/) | Swamp | 12 | 1500 m | Wraith Trophy x2 |
| `AltarRunehorn_TW` | [Runehorn](../runehorn/) | Mountains | 10 | 1500 m | Fenring Trophy x2 |

Place the trophies in the offering bowl of the arena. The boss appears 12 seconds later.

The arenas spawn in the middle of their biome, away from its edges. Every arena has a runestone: read it and the arena is put on your map.

Runehorn's arena has extra rules. It only spawns at least 100 m above sea level, on ground that is flat enough for its plateau and its stair, and never within 120 m of another location.

## Vegvisirs

| Location | Points to | Biome | Per world | Distance between two |
|---|---|---|---|---|
| `Vegvisir_location_Asmodeus_TW` | Asmodeus arena | Meadows | 15 | 1500 m |
| `Vegvisir_location_Svalt_TW` | Svält altar | Black Forest | 12 | 1000 m |
| `Vegvisir_location_Vrykolathas_TW` | Vrykolathas arena | Swamp | 12 | 1000 m |
| `Vegvisir_location_Runehorn_TW` | Runehorn arena | Mountains | 12 | 1000 m |

A vegvisir works like the vanilla ones: interact with it and the nearest arena of its boss is marked on your map. In 2.0 every stone has its own glowing carving and is dressed in the theme of its boss.

"Per world" is how many Valheim tries to place. A small or very watery world can end up with fewer.

## Locations in an existing world

Valheim only places locations while an area is generated, the first time someone comes near it. Areas you explored before you installed Monstrum 2.0 have no arenas or vegvisirs, and a world that already exists gets no Runehorn arena by itself. A console command places them for you:

| Type this | What it does |
|---|---|
| `monstrum world status` | Lists every Monstrum location: how many are in the world, how many are missing, and which are outdated. Changes nothing. |
| `monstrum world add` | Shows which missing locations it would place in explored areas. Changes nothing. |
| `monstrum world add start` | Saves the world, then places the missing locations. |
| `monstrum_locations` | Places every missing arena and vegvisir right away, Runehorn's included. Saves the world first. |
| `monstrum_locations AltarRunehorn_TW Vegvisir_location_Runehorn_TW` | The same for the locations you name. |

Player bases and the areas next to them are skipped. Add `force` to include them. Running a command again adds nothing new, so it is safe to repeat. Make a backup of your world first.

In an existing world the game often finds no spot for Runehorn's arena by itself, so `monstrum_locations` chooses his spots first: it checks every area of the world against the rules above. When the flat high ground is already taken by other locations, it also looks at lower mountain ground, so his arenas can stand lower in an existing world than in a new one.

You need to be in single player, the host, or an admin on a dedicated server. More on [Console commands](../console-commands/).

## Altars from Monstrum 1.7 after updating to 2.0

Monstrum 2.0 rebuilt the three older arenas. Altars that were generated with 1.7 look like the new ones, but miss the parts that are only made when an area is generated, such as the offering bowl. When the world loads, Monstrum 2.0 repairs those altars by itself, once. An altar with player buildings in it is not touched: the server log and the host console say where it is and which command fixes it.

| Type this | What it does |
|---|---|
| `monstrum world reset outdated start` | Rebuilds every outdated altar at the same spot. |
| `monstrum world reset AltarSvalt_TW force start` | Rebuilds that altar even when player buildings are in it. Those buildings are removed. |

Players, tamed creatures, tombstones and dropped items always stay.
