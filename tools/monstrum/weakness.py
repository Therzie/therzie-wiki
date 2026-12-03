"""Monstrum rows of src/data/tables/monstrum-weakness.json from the code dump (tools/codedump/dump.jsonl).

Rows of creatures Monstrum registers get health and resistances from the game; creatures the code no longer
registers are dropped from the Monstrum sections; registered creatures without a row are added.
Deep North rows (Monstrum - Deep North, a separate mod not in the dump) are left as they are.
Run from the wiki root after the dump: python tools/monstrum/weakness.py
"""
import json

DUMP, TABLE = "tools/codedump/dump.jsonl", "src/data/tables/monstrum-weakness.json"
KEEP_SECTIONS = {"Deep North"}  # Monstrum - Deep North, not in the dump
DN_BOSSES = {"Sythrak"}  # Monstrum - Deep North boss the sheet listed under Ashlands
RES = {"VeryWeak": "very weak", "Weak": "weak", "Normal": "normal", "Resistant": "resistant",
       "VeryResistant": "very resistant", "Immune": "immune", "Ignore": "immune"}
DMG = ["blunt", "slash", "pierce", "fire", "poison", "lightning", "spirit", "frost"]
# young are shown on their parent's page, not in this table (as before)
SKIP = {"FoxCub_TW", "RazorbackPiggy_TW", "BlackBearCub_TW", "GrizzlyBearCub_TW", "ProwlerCub_TW",
        "BearDeepNorthCub_TW"}

dump = [json.loads(l) for l in open(DUMP, encoding="utf-8")]
creatures = {r["prefab"]: r for r in dump if r["rec"] == "creature" and r["prefab"] not in SKIP}
by_name = {c["name"].lower(): c for c in creatures.values()}
table = json.load(open(TABLE, encoding="utf-8"))


def resist(c, old):
    r = {t: RES[c["resist"].get(t, "Normal")] for t in DMG}
    p = c["resist"].get("pickaxe", "Ignore")
    r["pickaxe"] = "n/a" if p == "Ignore" else RES[p]
    h = c["health"]
    r["health"] = str(int(h)) if h == int(h) else str(h)
    for k in ("damage", "elemental damage"):  # hand-written columns, kept
        if k in old: r[k] = old[k]
    return r


rows, seen, report = [], set(), []
for row in table["rows"]:
    if row["name"] in DN_BOSSES and row["section"] not in KEEP_SECTIONS:
        row["section"] = "Deep North"; report.append(f"moved {row['name']} to Deep North")
    if row["section"] in KEEP_SECTIONS:
        rows.append(row); continue
    c = by_name.get(row["name"].lower())
    if not c:
        report.append(f"removed {row['name']} (not registered by Monstrum)"); continue
    new = {"section": "Monstrum", "name": c["name"], "resist": resist(c, row["resist"])}
    changed = [f"{k} {row['resist'].get(k)} -> {v}" for k, v in new["resist"].items() if row["resist"].get(k) != v]
    if changed or new["name"] != row["name"]: report.append(f"updated {c['name']}: {', '.join(changed)}")
    rows.append(new); seen.add(c["prefab"])
for p, c in creatures.items():
    if p not in seen:
        rows.append({"section": "Monstrum", "name": c["name"], "resist": resist(c, {})}); report.append(f"added {c['name']}")

names = {c["name"] for c in creatures.values()}
assert all(r["section"] in KEEP_SECTIONS or r["name"] in names for r in rows)
table["rows"] = rows
with open(TABLE, "w", encoding="utf-8", newline="\n") as f:
    json.dump(table, f, ensure_ascii=False, indent=1)
print("\n".join(report))
