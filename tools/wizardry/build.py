"""Wizardry → wiki item YAML, from what the mod registers in game (tools/wizardry/dump.jsonl).

Writes one YAML per staff, set piece, circlet, ring, scroll, material, station, food, potion and creature: values, effects,
drops, spawns and the full recipe with amounts. An existing page is updated in place (same file, so links keep working), its
editorial fields (description, notes, tips, biome, hidden) win. The dump comes from _Tools/WikiDump/run_wizardry.sh on
Tjeb's PC, rerun it on every Wizardry release and check the tables below against the source, the menu dump cannot see them.

    python tools/wizardry/build.py
"""
import glob, json, os, re
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ITEMS = os.path.join(ROOT, "src", "data", "items")
SHEET = "Wizardry mod"
EDITORIAL = ["biome", "biome_guessed", "description", "notes", "tips", "hidden"]
DUMP = [json.loads(l) for l in open(os.path.join(ROOT, "tools", "wizardry", "dump.jsonl"), encoding="utf-8")]
REC = {(r["rec"], r["prefab"]): r for r in DUMP if r.get("prefab")}
SE = {r["prefab"]: r for r in DUMP if r["rec"] == "se"}

# ---- facts from the source of Wizardry 1.3.0 ----
SET_EITR = {"BF": 20, "Swamp": 25, "Mountain": 30, "Plains": 35, "Mistlands": 40}   # WizardryPlugin.cs, config "2 - Set eitr"
# MaximumRequiredStationLevel in WizardryPlugin.cs: upgrading never asks for more than this station level
MAX_LEVEL = {r"HelmetCircletBronze_\w+_TW": 2, r"HelmetCircletIron_\w+_TW": 4, r"HelmetCircletSilver_\w+_TW": 5, r"StaffBlackforest_TW": 3,
             r"StaffSurtling_TW": 5, r"(HelmetSpellslinger|ArmorSpellSlingerChest|ArmorSpellslingerLegs|CapeSpellslinger)_Black[Ff]orest_TW": 3}
BOSS_SHARD = {"ShardElder_TW": ("The Elder", 3), "ShardBonemass_TW": ("Bonemass", 4), "ShardModer_TW": ("Moder", 4),
              "ShardYagluth_TW": ("Yagluth", 5), "ShardQueen_TW": ("The Queen", 6)}   # Util/WarfareWizardryDrops_Patch.cs
EXTRA_DROP = {"ShardQueen_TW": [{"from": "Dvergr mages", "chance": "10%"}]}   # DropsFrom in WizardryPlugin.cs
TREES = {"EnchantedWoodBlackForest_TW": [("Pine trees in the Black Forest", "35%")], "EnchantedWoodSwamp_TW": [("Ancient trees in the Swamp", "35%")],
         "EnchantedWoodMountain_TW": [("Fir trees in the Mountains", "35%")], "EnchantedWoodPlains_TW": [("Birch trees in the Plains", "35%")],
         "EnchantedWoodMistlands_TW": [("Yggdrasil shoot logs in the Mistlands", "50% (3)"), ("Small Yggdrasil shoots in the Mistlands", "30%")]}   # Util/TreeDropPatches.cs
MUSHROOM = {"MushroomWitcheye_TW": "Black Forest", "MushroomDeathcap_TW": "Swamp", "MushroomWizardbutter_TW": "Mountains", "MushroomDevilstongue_TW": "Plains"}   # Util/Vegetation.cs
MUSHROOM_INFO = ["Wild mushrooms grow back 4 hours after picking", "Plant 1 with the Cultivator on cultivated ground: 2 mushrooms after 67 to 83 minutes",
                 "Since 1.3.0 there are two to three times as many, but only in areas nobody has explored yet"]
# secondary attack, health cost of the primary and of the secondary (m_attackHealthPercentage in the bundle)
STAFF = {"StaffBlackforest_TW": ("summons roots", 0, 0), "StaffSwamp_TW": ("poison area", 0, 0), "StaffMountain_TW": ("healing area", 0, 15),
         "StaffPlains_TW": ("meteors", 0, 12.5), "StaffMistlands_TW": ("lightning area", 0, 0), "StaffSurtling_TW": (None, 25, 0), "StaffGolem_TW": (None, 40, 0)}
BREWED = {"MeadEitrBlackForest_TW": "MeadBaseEitrBlackForest_TW", "MeadEitrMountain_TW": "MeadBaseEitrMountain_TW"}   # fermenter, 6 meads per base
BAKED = {"BerryCakePlains_TW": "UncookedBerryCakePlains_TW"}   # stone oven, 60 s
# Util/WarfareWizardryMonstrumItemSwap.cs: prefab -> (replaced ingredient, Monstrum item, amount)
WITH_MONSTRUM = {"HelmetCircletBronze_Hunter_TW": ("BoneFragments", "Troll Bone", 2), "HelmetCircletBronze_Sneak_TW": ("TrollHide", "Razorback Leather", 5)}
STATION_INFO = {"WizardTable_TW": ["Crafts mage sets, circlets, staff bases and staffs", "Highest level: 7, with all six extensions"],
                "ArcaneAnvil_TW": ["Crafts shards, scrolls, enchanted wood, staff cores, rings and enchanted circlets", "Adds 1 level to the Wizard Table",
                                   "Highest level: 6, with the other five extensions"],
                "WeavingLoom_TW": ["Crafts yarn and fabric bundles", "Adds 1 level to the Wizard Table and the Arcane Anvil"],
                "PotionCauldron_TW": ["Brews potions", "Adds 1 level to the Wizard Table and the Arcane Anvil"],
                **{f"WizardTable_ext{i}_TW": ["Adds 1 level to the Wizard Table and the Arcane Anvil"] for i in (2, 3, 4)}}
RENAMED = {"CapeSpellslingerBlackforest_TW": "CapeSpellslinger_Blackforest_TW", "MeadLumberjack_TW": "PotionLumberjack_TW"}   # wrong prefab names in the sheet
# pages the sheet did not have: prefab -> (kind, group, page it follows)
NEW = {"TrophySheep_TW": ("item", "Materials", "ShardQueen_TW"), "Lamb_TW": ("creature", "Creatures", "Sheep_TW"),
       "SummonedSurtling_TW": ("creature", "Summons", "SummonedSeeker_TW"), "SummonedGolem_TW": ("creature", "Summons", "SummonedSurtling_TW")}
SUMMONED_BY = {"SummonedSurtling_TW": "the Firestarter", "SummonedGolem_TW": "the Tarmancer", "SummonedSeeker_TW": "the Corrupted Mage"}
BIOME = [("Black ?forest|BF|Bronze|Elder|Lumberjack", "Black Forest"), ("Swamp|Iron|Bonemass|Surtling", "Swamp"), ("Mountain|Silver|Moder|FenringMage", "Mountains"),
         ("Plains|BM|Yagluth|Golem|GoblinMage", "Plains"), ("Mistlands|Carapace|Queen|Dverger|Seeker", "Mistlands"), ("GreydwarfMage", "Black Forest"),
         ("SkeletonMage", "Swamp"), ("Sheep_|Lamb", "Meadows")]
RES = {"Normal": "normal", "Weak": "weak", "VeryWeak": "very weak", "Resistant": "resistant", "VeryResistant": "very resistant", "Immune": "immune", "Ignore": "immune"}
RES_TYPES = ["blunt", "slash", "pierce", "fire", "poison", "lightning", "spirit", "frost"]


def num(v):
    v = round(float(v), 2)
    return int(v) if v.is_integer() else v


def slug(prefab):
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", prefab[:-3].replace("_", "-")).lower()


def span(sec):
    return f"{num(sec / 60)} min" if sec >= 60 else f"{num(sec)} s"


def effects(ref):
    """The value lines of a status effect as the game shows them, without its flavour text."""
    if not ref: return []
    se = SE[ref["prefab"]]; f = se["fields"]
    lines = re.sub(r"</?color[^>]*>", "", se["tooltip"]).strip().split("\n\n")[-1].split("\n")
    out, over = [], False
    for x in (l.strip() for l in lines):
        m = re.match(r"(Health|Stamina|Eitr): (\d+)$", x)
        if m:
            over = True; out.append(f'{m[1]}: +{m[2]} over {num(f["m_%sOverTimeDuration" % m[1].lower()])} s')
        elif x.startswith("Effect duration"): out.append(("Cooldown: " if over else "Duration: ") + span(f["m_ttl"]))
        elif re.search(r"\d", x): out.append(x)
        elif x.startswith("Damage modifier: "): out.append(x[17:].replace(" VS ", " vs "))
    stamina = [x for x in out if re.match(r"(Jump|Dodge|Swim|Run) stamina usage", x)]
    if len(stamina) == 4 and len({x.split(": ")[1] for x in stamina}) == 1:
        out = [f'Jump, dodge, swim and run stamina usage: {stamina[0].split(": ")[1]}'] + [x for x in out if x not in stamina]
    if not out and f.get("m_modifyAttackSkill") == "ElementalMagic" and f["m_damageModifier"] > 1:   # the game shows no line for this one
        out = [f'Elemental magic damage: +{num((f["m_damageModifier"] - 1) * 100)}%']
    assert out, ref
    return out


def recipe_of(r):
    recipes = [x for x in r["recipes"] if x["enabled"]]
    if not recipes: return None
    parts = lambda rc: [q for q in rc["reqs"] if not q["prefab"].startswith("Upgrader")]   # idols: only for the vanilla Forge of Potential
    rc = recipes[0]; craft = [q for q in parts(rc) if q["amount"] > 0]
    out = {"yields": rc["amount"], "station": rc["station"], "level": rc["level"], "materials": [q["name"].strip() for q in craft], "amounts": [q["amount"] for q in craft]}
    up = [q for q in parts(rc) if q["per_level"] > 0]
    if up and r["maxQuality"] > 1:
        out["upgrade"], out["upgrade_amounts"] = [q["name"].strip() for q in up], [q["per_level"] for q in up]
        cap = next((n for p, n in MAX_LEVEL.items() if re.fullmatch(p, r["prefab"])), None)
        if cap: out["max_level"] = cap
    if len(recipes) > 1:
        assert len(recipes) == 2 and recipes[1]["amount"] == rc["amount"] and recipes[1]["level"] == rc["level"], r["prefab"]
        out["alternative"], out["alternative_amounts"] = [q["name"].strip() for q in parts(recipes[1])], [q["amount"] for q in parts(recipes[1])]
    return out


def drops_of(c):
    out = []
    for d in c.get("manager_drops") or []:
        lo, hi = (num(x) for x in re.search(r"min=([\d.]+) max=([\d.]+)", d["Amount"]).groups())
        out.append({"from": d["name"].strip(), "chance": f'{num(d["DropChance"])}%' + (f" ({lo}-{hi})" if (lo, hi) != (1, 1) else "")})
    return out


CREATURES = {r["prefab"]: r for r in DUMP if r["rec"] == "creature"}


def creature(p, it):
    c = CREATURES[p]
    it["creature"] = {"health": num(c["health"]), "resist": {t: RES[c["resist"].get(t, "Normal")] for t in RES_TYPES}}
    spawn = [{"when": s["SpecificSpawnTime"], "chance": f'{num(s["SpawnChance"])}%'} for s in DUMP if s["rec"] == "spawner" and s["prefab"] == p]
    if spawn: it["creature"]["spawn"] = spawn
    it["drops"] = drops_of(c)
    info = []
    if c.get("eats"): info.append(f'Tameable; eats {", ".join(c["eats"])}')
    if p == "Lamb_TW": info.append("Young of the Darkhorn")
    if p in SUMMONED_BY: info.append(f"Summoned by {SUMMONED_BY[p]}")
    if info: it["info"] = info


def item(p, it):
    r = REC.get(("item", p)) or REC[("odb", p)]
    t = r["itemType"]; st, info = {}, []
    it["description"] = (r["description"] or "").strip()
    if t in ("Helmet", "Chest", "Legs", "Shoulder"):
        lv = r["maxQuality"] > 1
        st["armor"] = f'{num(r["armor"])} (+{num(r["armorPerLevel"])} per level)' if lv else num(r["armor"])
        if r["eitrRegen"]: st["eitr_regen"] = f'+{num(r["eitrRegen"] * 100)}%'
        st["durability"] = num(r["durability"]); st["weight"] = num(r["weight"])
        if lv: st["max_level"] = r["maxQuality"]
        if r["setName"]:
            key = re.search(r"spellslinger_(\w+)_TW", r["setName"])[1]; full = REC[("se", f"SetEffect_Spellslinger_{key}")]
            it["set"] = {"name": full["name"], "effects": effects(full) + [f"Eitr without food: +{SET_EITR[key]}"]}
            if "Circlet" in p: info.append(f'Counts as the hood of the {full["name"]} set')
    fx = effects(r["equipSE"]) + effects(r["consumeSE"])
    resist = {m.replace(":", " ") for m in r["damageMods"] or []} - {" ".join(x.split(" vs ")[::-1]) for x in fx}   # armor resistance the effect does not list already
    fx += [f'{m.split(" ")[1]} vs {m.split(" ")[0]}' for m in sorted(resist)]
    if fx: it["effect"] = " • ".join(fx)
    if r["food"]:
        it["food"] = {"health": num(r["food"]), "stamina": num(r["foodStamina"]), "eitr": num(r["foodEitr"])}
        st["duration"], st["healing"] = span(r["foodBurn"]), f'{num(r["foodRegen"])} hp/tick'
        if ("piece", p) in REC and REC[("piece", p)]["table"] == "Feaster": info.append("Can be placed on a table with the Serving Tray")
    if p.startswith("Staff") and t.startswith("TwoHanded"):
        mq = r["maxQuality"]; it["damage"] = {k: num(v) for k, v in r["damage"].items()}
        per = {k: v for k, v in r["damagePerLevel"].items() if k in it["damage"]}
        if mq > 1 and per: it["damage_max"] = {k: num(it["damage"][k] + v * (mq - 1)) for k, v in per.items()}
        it["skill"] = {"ElementalMagic": "Elemental Magic", "BloodMagic": "Blood Magic", "Clubs": "Clubs"}[r["skill"]]
        second, hp, hp2 = STAFF.get(p, (None, 0, 0))
        if r.get("eitr"): st["eitr"] = num(r["eitr"])
        if hp: st["use_health"] = f"{num(hp)}%"
        if second:
            it["effect"] = f"Secondary: {second}"; st["secondary_eitr"] = num(r["eitr2"])
            if hp2: st["secondary_health"] = f"{num(hp2)}%"
        st["durability"] = num(r["durability"])
        if mq > 1: st["max_level"] = mq
    base = BREWED.get(p) or BAKED.get(p)
    rc = recipe_of(REC[("item", base)] if base else r)
    if rc: it["recipe"] = rc
    if p in BREWED: info.append("The recipe makes the mead base, the Fermenter turns it into 6 meads")
    if p in BAKED: info.append("The recipe makes uncooked cakes, bake them in the Stone Oven for 1 minute")
    if p in WITH_MONSTRUM:
        gone, new, n = WITH_MONSTRUM[p]
        info.append(f'With Monstrum installed: {n} {new} instead of {next(q["name"].strip() for q in r["recipes"][0]["reqs"] if q["prefab"] == gone)}')
    if p in MUSHROOM: info += [f"Grows wild in the {MUSHROOM[p]}, in groups of 2 to 3"] + MUSHROOM_INFO
    dr = [{"from": n, "chance": ch} for n, ch in TREES.get(p, [])]
    if p in BOSS_SHARD: dr.append({"from": BOSS_SHARD[p][0], "chance": f"100% (1-{BOSS_SHARD[p][1]})"})
    dr += [{"from": c["name"], "chance": d["chance"]} for c in CREATURES.values() for d in drops_of(c) if d["from"] == r["name"]] + EXTRA_DROP.get(p, [])
    if dr: it["drops"] = dr
    if st: it["stats"] = st
    if info: it["info"] = info


def piece(p, it):
    r = REC[("piece", p)]
    it["description"] = r["description"]; it["info"] = STATION_INFO[p]
    it["recipe"] = {"yields": 1, "station": r["station"], "materials": [q["name"].strip() for q in r["reqs"]], "amounts": [q["amount"] for q in r["reqs"]]}


pages = {}
for f in glob.glob(os.path.join(ITEMS, "*.yaml")):
    d = yaml.safe_load(open(f, encoding="utf-8")) or {}
    if d.get("mod") == "wizardry": pages[RENAMED.get(d["prefab"], d["prefab"])] = (f, d)
# the order of the sheet stays the order on the site
SHEETS = ["Wizardry", "W.Food", "W.Creatures", SHEET]
order = sorted(pages, key=lambda p: (SHEETS.index(pages[p][1]["source"]["sheet"]), pages[p][1]["source"].get("row", 0), pages[p][1]["source"].get("col", 0)))
for p, (kind, group, after) in NEW.items():
    if p not in pages:
        order.insert(order.index(after) + 1, p); pages[p] = (os.path.join(ITEMS, slug(p) + ".yaml"), {"kind": kind, "group": group})

for i, p in enumerate(order):
    f, old = pages[p]
    r = CREATURES.get(p) or REC.get(("item", p)) or REC.get(("piece", p)) or REC[("odb", p)]   # fails when the mod no longer has it
    it = {"name": r["name"].strip(), "prefab": p, "mod": "wizardry", "kind": old["kind"], "group": old["group"].replace("Warlock", "Electromancer")}
    {"creature": creature, "piece": piece}.get(old["kind"], item)(p, it)
    biome = MUSHROOM.get(p) or next((b for rx, b in BIOME if re.search(rx, p)), None)
    if biome: it["biome"] = biome
    it.setdefault("description", ""); it["notes"] = ""
    for k in EDITORIAL:
        if old.get(k) not in (None, "", []) and not (k == "description" and old["source"]["sheet"] == SHEET): it[k] = old[k]
    it["checks"], it["source"] = [], {"sheet": SHEET, "row": i + 1}
    yaml.safe_dump(it, open(f, "w", encoding="utf-8", newline="\n"), sort_keys=False, allow_unicode=True, width=1000)
shown = set(order) | set(BREWED.values()) | set(BAKED.values())
print(len(order), "pages; in the mod without a page:", sorted(r["prefab"] for r in DUMP if r["rec"] in ("item", "piece", "creature") and r["prefab"] not in shown))
