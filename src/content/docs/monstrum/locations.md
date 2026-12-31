---
title: Monstrum locations
description: The boss altars and vegvisirs Monstrum adds to the world, where to find them and how to get them into an existing world.
---

Monstrum adds six locations to the world: an altar for each of its three bosses, and a vegvisir for each altar that leads you to it.

## Boss altars

| Location | Boss | Biome | Per world | Distance between two | Summon with |
|---|---|---|---|---|---|
| `AltarAsmodeus_TW` | [Asmodeus](../../items/boss-asmodeus/) | Meadows | 10 | 2000 m | Neck Trophy x2 |
| `AltarSvalt_TW` | [Svalt](../../items/boss-svalt/) | Black Forest | 15 | 1500 m | Greydwarf Shaman Trophy x2 |
| `AltarVrykolathas_TW` | [Vrykolathas](../../items/boss-vrykolathas/) | Swamp | 12 | 1500 m | Wraith Trophy x2 |

Place the trophies on the altar to summon its boss. The altars spawn in the middle ring of their biome, away from the world edge. Interact with the rune stone at an altar to put the altar on your map.

## Vegvisirs

| Location | Points to | Biome | Per world | Distance between two |
|---|---|---|---|---|
| `Vegvisir_location_Asmodeus_TW` | Asmodeus altar | Meadows | 15 | 1500 m |
| `Vegvisir_location_Svalt_TW` | Svalt altar | Black Forest | 12 | 1000 m |
| `Vegvisir_location_Vrykolathas_TW` | Vrykolathas altar | Swamp | 12 | 1000 m |

A vegvisir works like the vanilla ones: interact with it and the nearest altar of its boss is marked on your map.

The numbers are the same in Monstrum 1.7 and 2.0. "Per world" is how many Valheim tries to place; a small or very watery world can end up with fewer.

## Locations in an existing world

Valheim only places locations while an area is generated, the first time someone comes near it. Areas you explored before you installed Monstrum have no altars or vegvisirs. TherzieLibrary has a console command that places them for you:

| Type this | What it does |
|---|---|
| `monstrum world status` | Lists every Monstrum location: how many are in the world, how many are missing, and which are outdated. Changes nothing. |
| `monstrum world add` | Shows which missing locations it would place in explored areas. Changes nothing. |
| `monstrum world add start` | Saves the world, then places the missing locations. |
| `monstrum world add AltarSvalt_TW start` | The same for one location. Several names can follow each other. |
| `monstrum_locations` | Places the missing altars and vegvisirs right away, also in explored areas, without saving the world first. Add `force` to include player bases. |

Player bases and the areas next to them are skipped. Add `force` to include them. Running it again adds nothing, so it is safe to repeat.

:::caution[With Upgrade World]
With Monstrum 1.7 and Upgrade World both installed, `monstrum` is Monstrum's own Upgrade World command: it places every missing altar and vegvisir at once, player bases included, with no preview. Use `therzie world` instead for the commands above.
:::

### Altars from Monstrum 1.7 after updating to 2.0

Monstrum 2.0 rebuilt the three altars. Altars that were generated with 1.7 look like the new ones, but miss the parts that are only made when an area is generated, such as the offering bowl. When the world loads, Monstrum 2.0 repairs those altars by itself, once. An altar with player buildings in it is not touched: the server log and the host console say where it is and which command fixes it:

| Type this | What it does |
|---|---|
| `monstrum world reset outdated start` | Rebuilds every outdated altar at the same spot. |
| `monstrum world reset AltarSvalt_TW force start` | Rebuilds that altar even when player buildings are in it. Those buildings are removed. |

Players, tamed creatures, tombstones and dropped items always stay. More about these commands: [console commands](../../library/console-commands/).
