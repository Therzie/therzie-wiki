"""src/data/tables/monstrum-weakness.json from tools/monstrum/creatures.tsv: every creature of the current Monstrum release with the
health and damage modifiers of the running game (Tjeb 2026-12-23: the old table had creatures that no longer exist and old values).

creatures.tsv comes from the WarfareQA step WikiCreatures (release DLLs, throwaway world). Rerun both on every Monstrum release:
    python tools/monstrum/weakness.py
"""
import json

SRC, TABLE = "tools/monstrum/creatures.tsv", "src/data/tables/monstrum-weakness.json"
RES = {"VeryWeak": "very weak", "Weak": "weak", "Normal": "normal", "Resistant": "resistant",
       "VeryResistant": "very resistant", "Immune": "immune", "Ignore": "immune"}
DMG = ["blunt", "slash", "pierce", "fire", "poison", "lightning", "spirit", "frost"]
NAMES = {"Skeleton_DeepNorth": "Frozen Souls"}   # Monstrum's three variants live on this vanilla prefab
# by biome, Meadows to Deep North, bosses and their summons with their biome; young are shown on their parent's page
ORDER = ["Fox_TW", "BossAsmodeus_TW", "Razorback_TW", "BlackBear_TW", "GDAncientShaman_TW", "GDAncientShaman_rootspawn_TW", "BossSvalt_TW",
         "BurningHunger_TW", "RottingElk_TW", "Rotmaw_TW", "HelWraith_TW", "BossVrykolathas_TW", "DamnedOne_TW", "Shark_TW", "GrizzlyBear_TW",
         "ObsidianGolem_TW", "Prowler_TW", "BearDeepNorth_TW", "Skeleton_DeepNorth"]
YOUNG = {"FoxCub_TW", "RazorbackPiggy_TW", "BlackBearCub_TW", "GrizzlyBearCub_TW", "ProwlerCub_TW", "BearDeepNorthCub_TW"}
VANILLA = {"JotunWitch"}   # Hexen: a vanilla creature Monstrum only adjusts, not listed (Tjeb 2026-12-23)

found = {}
for line in open(SRC, encoding="utf-8"):
    c = line.rstrip("\n").split("\t")
    if c[0] == "C": found[c[1]] = c
assert set(ORDER) | YOUNG | VANILLA == set(found), set(found) ^ (set(ORDER) | YOUNG | VANILLA)

rows = []
for prefab in ORDER:
    _, _, name, health, _, mods, _ = found[prefab]
    m = dict(x.split("=") for x in mods.split(","))
    resist = {t: RES[m[t]] for t in DMG}
    resist["pickaxe"] = "n/a" if m["pickaxe"] == "Ignore" else RES[m["pickaxe"]]
    resist["health"] = health
    rows.append({"section": "Monstrum", "name": NAMES.get(prefab, name), "resist": resist})
with open(TABLE, "w", encoding="utf-8", newline="\n") as f:
    json.dump({"source": SRC, "types": DMG + ["pickaxe", "health"], "rows": rows}, f, ensure_ascii=False, indent=1)
print(len(rows), "creatures")
