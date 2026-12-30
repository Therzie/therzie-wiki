---
title: Config
description: How the Monstrum 2.0 config file is laid out and the settings that matter most, with their defaults.
---

:::note[Early Access]
This page describes Monstrum 2.0 Early Access. Names and defaults can still change.
:::

The settings are in `BepInEx/config/Therzie.Monstrum.cfg`. The file is made on the first start with the mod. On a server the settings of the server apply to every player.

This page lists the settings that change how the mod plays. It is not a full list of every entry in the file.

## Layout

| Section | What is in it |
|---|---|
| `1 - General` | General settings |
| `2 - Balance` | Balance settings that belong to no single creature |
| `3 - Creatures \| <biome> \| <Name> (<prefab>)` | One section per creature: spawn, taming and its own settings |
| `4 - Bosses \| <biome> \| <Name> (<prefab>)` | One section per mini-boss |
| `5 - Boss weapons` | `Boss weapons craftable`, and one section per boss weapon below it |
| `6 - Items \| Food / Saddles / Trophies / Materials \| <item>` | One section per item |

The biomes are numbered in order of progression: `1 Meadows`, `2 Black Forest`, `3 Ocean`, `4 Swamp`, `5 Mountains`, `6 Plains`, `7 Mistlands`, `8 Ashlands`, `9 Deep North`. A creature section looks like `3 - Creatures | 5 Mountains | Ridgebreaker (GrizzlyBear_TW)`.

A config from an older version is moved to this layout on the first start. Settings you changed are kept.

## Creature spawns

Every creature that spawns in the world has `Enable <name>` and one or more spawn chances in its section. A spawn chance is the chance in percent each time the game checks an area.

| Creature | Setting | Default |
|---|---|---|
| Snarler | Spawn chance (day) / (night) | 16 / 20 |
| Duskclaw | Enable Black Bear, Spawn chance | On, 18 |
| Duskclaw | Enable vanilla Bear | On |
| Razorback | Spawn chance | 18 |
| Bloodgill | Spawn chance (day) / (night) | 3 / 6 |
| Serpent | Spawn chance (night) / (day) / (rain and storm) | 5 / 1.5 / 8 |
| Serpent | Serpent rework | On |
| Rotting Elk | Spawn chance | 25 |
| Rotmaw | Spawn chance (day) / (night) | 8 / 20 |
| Ridgebreaker | Spawn chance (no stars) / (with stars) | 15 / 19 |
| Obsidian Golem | Spawn chance | 10 |
| Prowler | Spawn chance (day) / (night) | 8 / 16 |
| Thornbloom | Enable Thornbloom | On |
| Thornbloom | Spawn chance (open ground) / (Yggdrasil roots) | 10 / 25 |
| Snowmauler | World spawn chance, World spawn max | 10, 2 |
| Frostmaw | World spawn chance, World spawn max | 5, 1 |

Some settings still use the older names of the creatures, such as `Enable Black Bear` for the Duskclaw.

## Taming and cubs

| Setting | Where | Default |
|---|---|---|
| Taming time | Every tameable creature | See [Taming and mounts](../taming-and-mounts/) |
| Fed duration | Every tameable creature | 600 |
| Wild spawn chance | Every cub | 3 |

`Wild spawn chance` is the chance in percent that a cub joins its parent when the parent spawns in the wild.

## Boss weapons

| Setting | Section | Default | What it does |
|---|---|---|---|
| Boss weapons craftable | `5 - Boss weapons` | Off | On: the boss weapons can also be crafted, for four times the per level materials plus the boss trophy. See [Boss weapons](../boss-weapons/). |
| Lifesteal percent | Blood Thirster | 10 | Share of the damage dealt that heals you. |
| Lifesteal cap percent of max health | Blood Thirster | 5 | The most one hit can heal, as a share of your maximum health. |

## Deep North

| Setting | Default | What it does |
|---|---|---|
| Deep North skeletons enabled | On | Turns the Deep North skeletons into Frozen Souls. |
| Deep North skeleton health | 800 | |
| Deep North skeleton spawns day max / night max | 3 / 3 | |
| Deep North skeleton spawns night chance | 15 | |
| Remove frozen greydwarves | Off | |
| Hexen air phase extra height | 2.5 | |

The Frostmaw section also holds settings for its dive, its ram on boats, its view range (90) and a damage multiplier (1).

## Ashlands

| Setting | Default | What it does |
|---|---|---|
| Putrid Hole Morgen respawn (minutes) | 30 | Minutes after a Morgen in a Putrid Hole is killed before a new one can spawn. 0 means never, as in vanilla. |
| World Morgen spawn chance | 15 | Chance in percent that a Morgen spawns in the open Ashlands. Vanilla is 5. |
| World Morgen spawn interval (seconds) | 1500 | Seconds between two checks. Vanilla is 4000. |
