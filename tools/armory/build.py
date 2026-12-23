"""Armory → wiki item YAML, from what the mod registers in game (tools/armory/dump.jsonl).

Writes one YAML per armor piece, plus the belt, the cape and the Armory station: name, armor value, set effects, station and
full recipe with amounts. An existing page is updated in place (same file, so links keep working), its editorial fields
(description, notes, tips, biome, hidden) win. Pages of items Armory no longer registers are removed unless they have
editorial text. The dump comes from _Tools/WikiDump/run.sh on Tjeb's PC, rerun it on every Armory release.

    python tools/armory/build.py
"""
import glob, json, os, re
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ITEMS = os.path.join(ROOT, "src", "data", "items")
SHEET = "Armory mod"
EDITORIAL = ["biome", "biome_guessed", "description", "notes", "tips", "hidden"]
DUMP = [json.loads(l) for l in open(os.path.join(ROOT, "tools", "armory", "dump.jsonl"), encoding="utf-8")]
# upgrade tier in the prefab name; without one it is the base set
TIERS = [("BM", "Blackmetal"), ("Iron", "Iron"), ("Silver", "Silver"), ("Carapace", "Carapace"), ("Flametal", "Flametal")]
# the Forge of Potential idol of a recipe tells the biome the piece belongs to
IDOL_BIOME = {"0": "Meadows", "1": "Black Forest", "2": "Swamp", "3": "Mountains", "4": "Plains", "5": "Mistlands", "6": "Ashlands"}

# Util/ArmoryMaterialSwap.cs: with Monstrum installed these ingredients change when the player spawns, so the menu dump shows the
# recipe without Monstrum. prefab -> (replaced ingredient, Monstrum item, amount, per level)
WITH_MONSTRUM = {"ArmorLeatherLegs_TW": ("DeerHide", "Fox Pelt", 3, 2), "ArmorLeatherChest_TW": ("LeatherScraps", "Fox Pelt", 3, 2),
                 "ArmorVidarChest_TW": ("WolfPelt", "Grizzly Pelt", 4, 2), "HelmetRazorback_TW": ("TrophyBoar", "Razorback Trophy", 1, 0)}


def num(v):
    v = round(float(v), 2)
    return int(v) if v.is_integer() else v


def key(name):   # only to find sheet pages without a prefab: spelling and plural differ there
    return re.sub(r"[^a-z]", "", name.lower().replace("assassin", "assasin")).replace("leggings", "legging")


def slug(prefab):
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", prefab[:-3].replace("_", "-")).lower()


def effects(se):
    lines = re.sub(r"</?color[^>]*>", "", (se or {}).get("tooltip") or "").split("\n")
    return [x.strip().rstrip(".") for x in lines if x.strip()]


def recipe_of(reqs, station, level, amount, max_quality):
    reqs = [q for q in reqs if not q["prefab"].startswith("Upgrader")]   # idols: only for the vanilla Forge of Potential
    craft = [q for q in reqs if q["amount"] > 0]
    out = {"yields": amount, "station": station, "materials": [q["name"].strip() for q in craft], "amounts": [q["amount"] for q in craft]}
    if level: out["level"] = level
    up = [q for q in reqs if q["per_level"] > 0]
    if up and max_quality > 1:
        out["upgrade"], out["upgrade_amounts"] = [q["name"].strip() for q in up], [q["per_level"] for q in up]
    return out


out = {}
for r in DUMP:
    p = r["prefab"]
    if r["rec"] == "piece":
        out[p] = {"name": "Armory Station", "prefab": p, "mod": "armory", "kind": "item", "group": "Extra",
                  "effect": "Built in smelter and chest; station level from Forge extensions",
                  "recipe": recipe_of(r["reqs"], r["station"], None, 1, 1)}
        continue
    armor = r["itemType"] in ("Helmet", "Chest", "Legs")
    it = {"name": r["name"], "prefab": p, "mod": "armory", "kind": "armor" if armor else "item", "group": r["setSE"]["name"] if armor else "Extra"}
    st = {}
    if armor:
        tier = next((t for s, t in TIERS if s in p), None)
        if tier: it["tier"] = tier
        it["set"] = {"name": it["group"], "effects": effects(r["setSE"])}
    else:
        fx = [x + (f" (set of {r['setSize']})" if r["setSE"] else "") for x in effects(r["equipSE"] or r["setSE"])]
        it["effect"] = "; ".join(x for x in fx if re.search(r"[+-]\d", x))   # the flavour line above the values is left out
    if r["itemType"] != "Utility":
        st["armor"] = f'{num(r["armor"])} (+{num(r["armorPerLevel"])} per level)'
        st["durability"] = f'{num(r["durability"])} (+{num(r["durabilityPerLevel"])} per level)'
    if r["movement"]: st["movement"] = f'{num(r["movement"] * 100):+}%'
    if r["damageMods"]: st["resistance"] = ", ".join(re.sub(r"(?<=[a-z])(?=[A-Z])", " ", m).replace(":", ": ") for m in r["damageMods"])
    st["weight"] = num(r["weight"])
    if r["maxQuality"] > 1: st["max_level"] = r["maxQuality"]
    if armor: st["upgrade"] = it.get("tier", "Base")
    it["stats"] = st
    rc = next(x for x in r["recipes"] if x["enabled"])
    it["recipe"] = recipe_of(rc["reqs"], rc["station"], rc["level"], rc["amount"], r["maxQuality"])
    if p in WITH_MONSTRUM:
        gone, new, n, per = WITH_MONSTRUM[p]
        name = next(q["name"].strip() for q in rc["reqs"] if q["prefab"] == gone)   # fails when the recipe no longer has it
        it["info"] = [f"With Monstrum installed: {n} {new} instead of {name}" + (f" (+{per} per level)" if per else "")]
    it["description"] = (r["description"] or "").strip()
    it["_biome"] = next((IDOL_BIOME.get(q["prefab"][8]) for q in rc["reqs"] if q["prefab"].startswith("Upgrader")), None)
    out[p] = it

pages = {}
for f in glob.glob(os.path.join(ITEMS, "*.yaml")):
    d = yaml.safe_load(open(f, encoding="utf-8")) or {}
    if d.get("mod") == "armory": pages[f] = d
by_prefab = {d["prefab"]: f for f, d in pages.items() if d.get("prefab")}
by_name = {key(d["name"]): f for f, d in pages.items() if not d.get("prefab")}

report = {"new": [], "updated": [], "removed": [], "kept": []}
used = set()
for i, (p, it) in enumerate(out.items()):
    f = by_prefab.get(p) or by_name.get(key(it["name"]))
    old = pages.get(f, {})
    report["updated" if f else "new"].append(p)
    f = f or os.path.join(ITEMS, slug(p) + ".yaml")
    used.add(f)
    biome = it.pop("_biome", None)
    if biome: it["biome"] = biome
    it.setdefault("description", "")
    it["notes"] = ""
    for k in EDITORIAL:
        if old.get(k) not in (None, "", []): it[k] = old[k]
    it["checks"], it["source"] = [], {"sheet": SHEET, "row": i + 1}
    yaml.safe_dump(it, open(f, "w", encoding="utf-8", newline="\n"), sort_keys=False, allow_unicode=True, width=1000)
for f, d in pages.items():
    if f in used: continue
    if any(d.get(k) for k in ("description", "notes", "tips")): report["kept"].append(d["name"]); continue
    os.remove(f); report["removed"].append(d["name"])
for k, v in report.items():
    print(f"{k}: {len(v)}" + ("  " + ", ".join(v) if v and k != "updated" else ""))
