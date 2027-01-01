#!/usr/bin/env python3
"""Build the plugins, marketplace file and ZIPs from skills/, workflows/ and scripts/catalog.json.

  python3 scripts/build.py           rebuild everything
  python3 scripts/build.py --check   check the rules and that the built files are up to date

Edit skills/, workflows/ and scripts/catalog.json only. plugins/, zips/ and
.claude-plugin/marketplace.json are generated.
"""
import filecmp
import json
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = json.loads((ROOT / "scripts/catalog.json").read_text(encoding="utf-8"))
AUTHOR = {"name": "Ashaki Sorrell", "url": "https://github.com/Ashaki509"}
REPO = "https://github.com/Ashaki509/claude-skills"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def build(out):
    entries = []
    for p in CATALOG["plugins"]:
        home = out / "plugins" / p["name"]
        write_json(home / ".claude-plugin/plugin.json", {
            "name": p["name"], "version": CATALOG["version"], "description": p["description"],
            "author": AUTHOR, "homepage": REPO, "repository": REPO, "license": "MIT",
            "keywords": p["keywords"],
        })
        for kind in ("workflows", "skills"):
            for name in p[kind]:
                shutil.copytree(ROOT / kind / name, home / "skills" / name)
        shutil.copy(ROOT / "LICENSE", home / "LICENSE")
        entries.append({"name": p["name"], "source": f"./plugins/{p['name']}",
                        "description": p["description"], "category": "productivity"})
    write_json(out / ".claude-plugin/marketplace.json", {
        "name": CATALOG["marketplace"], "description": CATALOG["description"],
        "owner": AUTHOR, "plugins": entries,
    })
    (out / "zips").mkdir(parents=True)
    for folder in sorted((ROOT / "skills").iterdir()):
        with zipfile.ZipFile(out / "zips" / f"{folder.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(folder.rglob("*")):
                if f.is_file():
                    # A fixed date keeps unchanged ZIPs identical between builds.
                    info = zipfile.ZipInfo(f"{folder.name}/{f.relative_to(folder).as_posix()}", (2026, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = 0o644 << 16
                    z.writestr(info, f.read_bytes())


def frontmatter(path):
    m = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    fields = dict(re.findall(r"^([\w-]+):\s*(.+)$", m.group(1), re.M)) if m else {}
    return {k: v.strip().strip('"') for k, v in fields.items()}


def check():
    errors = []
    listed = {"skills": [], "workflows": []}
    for p in CATALOG["plugins"]:
        for kind in listed:
            listed[kind] += p[kind]
        for w in p["workflows"]:
            text = (ROOT / "workflows" / w / "SKILL.md").read_text(encoding="utf-8")
            for other in CATALOG["plugins"]:
                if other is not p:
                    errors += [f"workflow {w} uses {s}, which is in another plugin"
                               for s in other["skills"] if re.search(rf"\b{s}\b", text)]
    for kind, names in listed.items():
        on_disk = {d.name for d in (ROOT / kind).iterdir() if d.is_dir()}
        errors += [f"{kind}/{n} is not in the catalog" for n in sorted(on_disk - set(names))]
        errors += [f"{kind}/{n} is in the catalog but missing" for n in sorted(set(names) - on_disk)]
        errors += [f"{n} is in more than one plugin" for n in sorted({n for n in names if names.count(n) > 1})]
        for n in sorted(on_disk):
            meta = frontmatter(ROOT / kind / n / "SKILL.md")
            if meta.get("name") != n:
                errors.append(f"{kind}/{n}: the name must match the folder")
            if not 1 <= len(meta.get("description", "")) <= 1024:
                errors.append(f"{kind}/{n}: the description must be 1 to 1,024 characters")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for n in listed["skills"] + listed["workflows"]:
        if n not in readme:
            errors.append(f"README.md does not mention {n}")
    for f in ROOT.rglob("*.md"):
        if "\u2014" in f.read_text(encoding="utf-8"):
            errors.append(f"{f.relative_to(ROOT)}: contains an em dash")
    with tempfile.TemporaryDirectory() as tmp:
        build(Path(tmp))
        for top in ("plugins", "zips", ".claude-plugin"):
            want = {f.relative_to(tmp) for f in (Path(tmp) / top).rglob("*") if f.is_file()}
            have = {f.relative_to(ROOT) for f in (ROOT / top).rglob("*") if f.is_file()}
            stale = want ^ have | {f for f in want & have if not same(Path(tmp) / f, ROOT / f)}
            errors += [f"{f} is out of date: run scripts/build.py" for f in sorted(stale)]
    return errors


def same(a, b):
    if a.suffix != ".zip":
        return filecmp.cmp(a, b, shallow=False)
    with zipfile.ZipFile(a) as x, zipfile.ZipFile(b) as y:
        return {i.filename: i.CRC for i in x.infolist()} == {i.filename: i.CRC for i in y.infolist()}


if __name__ == "__main__":
    if "--check" in sys.argv:
        problems = check()
        print("\n".join(problems) or "All checks passed")
        sys.exit(bool(problems))
    for top in ("plugins", "zips", ".claude-plugin"):
        shutil.rmtree(ROOT / top, ignore_errors=True)
    build(ROOT)
    print(f"Built {len(CATALOG['plugins'])} plugins and {len(list((ROOT / 'zips').iterdir()))} ZIPs")
