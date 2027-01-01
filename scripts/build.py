#!/usr/bin/env python3
"""Checks every skill, then rebuilds the README tables, pack pages, plugin marketplace, zips and catalog.json.

Run it after changing a skill or packs.json:  python scripts/build.py
Check without writing anything:               python scripts/build.py --check
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "ElC-byte/Lokuna-tools"
BLOB = f"https://github.com/{REPO}/blob/main"
CHECK = "--check" in sys.argv
errors, stale = [], []


def write(path, data):
    path = ROOT / path
    data = data.encode() if isinstance(data, str) else data
    if path.exists() and path.read_bytes().replace(b"\r\n", b"\n") == data.replace(b"\r\n", b"\n"):
        return
    if CHECK:
        stale.append(str(path.relative_to(ROOT)))
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def excerpt(body):
    """A real piece of the skill to show in listings: the first example message, or else the first table."""
    quotes = re.findall(r"(?:^>.*\n?){5,}", body, re.M)
    tables = re.findall(r"(?:^\|.*\n?){4,}", body, re.M)
    text = next(iter(quotes or tables), "").strip()
    return "\n".join(text.split("\n")[:22])


def read_skill(name):
    folder = ROOT / "skills" / name
    file = folder / "SKILL.md"
    if not file.exists():
        errors.append(f"{name}: no SKILL.md")
        return None
    text = file.read_text(encoding="utf-8").replace("\r\n", "\n")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        errors.append(f"{name}: no frontmatter")
        return None
    head, body = match.groups()
    found = dict(re.findall(r"^([a-z-]+): (.*)$", head, re.M))
    description = found.get("description", "")
    if found.get("name") != name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"{name}: the name must match the folder, in lowercase with hyphens")
    if not 1 <= len(description) <= 1024:
        errors.append(f"{name}: the description has {len(description)} characters, and the limit is 1024")
    if ": " in description and not description.startswith('"'):
        errors.append(f"{name}: a colon in the description breaks the YAML")
    if "Use when" not in description:
        errors.append(f"{name}: the description doesn't say when to use it")
    if body.count("\n") > 500:
        errors.append(f"{name}: SKILL.md is over 500 lines")
    if body.count("```") % 2:
        errors.append(f"{name}: a code block isn't closed")
    names = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
    for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)#]+)", body):
        if not (folder / link).exists():
            errors.append(f"{name}: broken link {link}")
    for script in re.findall(r"python (scripts/\S+\.py)", body):
        if not (folder / script).exists():
            errors.append(f"{name}: missing {script}")
    related = body.split("## Related skills")[-1] if "## Related skills" in body else ""
    for other in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", related):
        if other not in names:
            errors.append(f"{name}: related skill {other} doesn't exist")
    evals = folder / "evals" / "evals.json"
    if not evals.exists() or not json.loads(evals.read_text(encoding="utf-8"))["evals"]:
        errors.append(f"{name}: no test prompts in evals/evals.json")
    files = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    return {"description": description, "words": len(re.findall(r"\w+", body)), "outline": re.findall(r"^## (.+)$", re.sub(r"```.*?```", "", body, flags=re.S), re.M), "excerpt": excerpt(body),
            "files": [f for f in files if not f.startswith("evals/")]}


def zip_skill(name, files):
    path = ROOT / "dist" / f"{name}.zip"
    want = {f"{name}/{f}": (ROOT / "skills" / name / f).read_bytes().replace(b"\r\n", b"\n") for f in files}
    if path.exists():
        with zipfile.ZipFile(path) as z:
            if {i: z.read(i) for i in z.namelist()} == want:
                return
    if CHECK:
        stale.append(f"dist/{name}.zip")
        return
    path.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for inside, data in sorted(want.items()):
            z.writestr(zipfile.ZipInfo(inside, (2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)


def main():
    packs = json.loads((ROOT / "packs.json").read_text(encoding="utf-8"))
    listed = [s["name"] for p in packs for s in p["skills"]]
    folders = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
    if sorted(listed) != folders:
        errors.append(f"packs.json and skills/ don't match: {sorted(set(listed) ^ set(folders))}")
    for p in packs:
        for s in p["skills"]:
            s.update(read_skill(s["name"]) or {})
    if errors:
        sys.exit("\n".join(errors))

    tables = []
    for p in packs:
        rows = "\n".join(f"| [**{s['name']}**](skills/{s['name']}/SKILL.md) | {s['line']} | [zip](dist/{s['name']}.zip) |" for s in p["skills"])
        tables.append(f"### {p['title']}\n\n{p['line']} [See what's in it](packs/{p['id']}/README.md), or install all {len(p['skills'])}:\n\n```\nclaude plugin install {p['id']} --marketplace {REPO}\n```\n\n| Skill | What it does | Download |\n| --- | --- | --- |\n{rows}")
        parts = []
        for s in p["skills"]:
            gets = "\n".join(f"- {g}" for g in s["get"])
            parts.append(f"## [{s['title']}](../../skills/{s['name']}/SKILL.md)\n\n{s['line']}\n\n{gets}\n\n**Install only this one:**\n\n```\nclaude plugin install {s['name']} --marketplace {REPO}\n```\n\n**Try it:**\n\n> {s['try']}\n\n[Open the skill](../../skills/{s['name']}/SKILL.md) · [Download the zip](../../dist/{s['name']}.zip)")
        write(f"packs/{p['id']}/README.md", f"""# {p['title']} skills

{p['line']} {len(p['skills'])} free skills for Claude Code, Claude and other AI agents, made by [Lokuna](https://www.lokuna.com).

## Install all {len(p['skills'])}

For Claude Code, run this in your terminal:

```
claude plugin install {p['id']} --marketplace {REPO}
```

For Cursor, Codex and other agents:

```
npx skills add {REPO} {' '.join('--skill ' + s['name'] for s in p['skills'])}
```

""" + "\n\n".join(parts) + "\n\n---\n\n[All skills](../../README.md)\n")
    for s in (s for p in packs for s in p["skills"]):
        zip_skill(s["name"], s["files"])

    readme = (ROOT / "README.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    block = "<!-- skills:start -->\n" + "\n\n".join(tables) + "\n<!-- skills:end -->"
    write("README.md", re.sub(r"<!-- skills:start -->.*<!-- skills:end -->", lambda _: block, readme, flags=re.S))
    plugins = [{"name": "retention", "source": "./", "strict": False, "description": f"All {len(listed)} Lokuna skills for SaaS founders", "license": "MIT", "homepage": "https://www.lokuna.com", "skills": [f"./skills/{n}" for n in listed]}]
    plugins += [{"name": p["id"], "source": "./", "strict": False, "description": f"{p['title']}: {p['line']}", "license": "MIT", "homepage": "https://www.lokuna.com", "skills": [f"./skills/{s['name']}" for s in p["skills"]]} for p in packs]
    plugins += [{"name": s["name"], "source": "./", "strict": False, "description": s["line"], "license": "MIT", "homepage": "https://www.lokuna.com", "keywords": s["keywords"], "skills": [f"./skills/{s['name']}"]} for p in packs for s in p["skills"]]
    names = [x["name"] for x in plugins]
    if len(names) != len(set(names)):
        sys.exit("A pack and a skill can't have the same name")
    write(".claude-plugin/marketplace.json", json.dumps({"name": "lokuna-tools", "owner": {"name": "Lokuna"}, "metadata": {"description": "Free AI agent skills for SaaS retention, billing, customer emails and founder decisions"}, "plugins": plugins}, indent=2, ensure_ascii=False) + "\n")
    write("catalog.json", json.dumps([{**p, "url": f"https://github.com/{REPO}/tree/main/packs/{p['id']}#readme", "skills": [{**s, "url": f"{BLOB}/skills/{s['name']}/SKILL.md", "zip": f"https://github.com/{REPO}/raw/main/dist/{s['name']}.zip"} for s in p["skills"]]} for p in packs], indent=1, ensure_ascii=False) + "\n")
    if stale:
        sys.exit("Out of date, run python scripts/build.py:\n" + "\n".join(stale))
    print(f"{len(listed)} skills in {len(packs)} packs are valid.")


if __name__ == "__main__":
    main()
