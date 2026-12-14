"""Mod CHANGELOG.md -> wiki page src/content/docs/<mod>/changelog.md, newest release first.

Usage: python tools/changelog/build.py <mod> <path to CHANGELOG.md or release zip> [--oldest-first]
Pass --oldest-first when the source lists releases oldest first (Warfare: 2.0.0, then patch 5 ... 7.7).
Headings without a digit (upgrade notes) are kept at the top as a note.
"""
import re, sys, zipfile, pathlib

TITLES = {"warfare": "Warfare", "monstrum": "Monstrum", "armory": "Armory", "wizardry": "Wizardry"}


def read(src):
    if src.endswith(".zip"):
        return zipfile.ZipFile(src).read("CHANGELOG.md").decode("utf-8")
    return pathlib.Path(src).read_text(encoding="utf-8")


def build(mod, text, oldest_first):
    notes, sections, cur = [], [], None
    for line in text.replace("\r\n", "\n").split("\n"):
        m = re.match(r"^#{1,6}\s+(.*)$", line)
        if m and re.search(r"\d", m.group(1)) and not m.group(1).lower().startswith(("since", "upgrading")):
            cur = [m.group(1).strip(), []]
            sections.append(cur)
        elif m and cur:
            cur[1].append(f"**{m.group(1).strip()}**")   # a heading inside a release (flavour line) stays with that release
        elif m:
            notes.append(m.group(1).strip())
        elif cur:
            cur[1].append(line)
        elif line.strip():
            notes.append(line.strip())
    assert sections, "no release headings found"
    if oldest_first:
        sections.reverse()
    name = TITLES.get(mod, mod.capitalize())
    out = ["---", f"title: {name} changelog", f"description: Every {name} release and Early Access patch, newest first.", "---", ""]
    out += [f"Every {name} release, newest first. The same text ships as CHANGELOG.md with the mod.", ""]
    out += [f":::note\n{n}\n:::\n" for n in notes]
    for head, body in sections:
        out += [f"## {head}", ""] + [l for l in "\n".join(body).strip("\n").split("\n")] + [""]
    return "\n".join(out).rstrip() + "\n"


if __name__ == "__main__":
    mod, src = sys.argv[1], sys.argv[2]
    page = build(mod, read(src), "--oldest-first" in sys.argv)
    dst = pathlib.Path(__file__).resolve().parents[2] / "src/content/docs" / mod / "changelog.md"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(page, encoding="utf-8", newline="\n")
    print(dst, page.count("\n## "), "releases")
