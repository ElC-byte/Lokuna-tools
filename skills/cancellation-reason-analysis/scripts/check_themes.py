#!/usr/bin/env python3
"""Checks themes against the original answers: IDs exist, quotes are word for word, counts are right. Standard library only.

Example:
  python check_themes.py answers.csv themes.json --id id --text text
"""
import argparse
import csv
import json
import re
import sys


def plain(text):
    """Ignore only differences in spacing and curly or straight quotation marks."""
    for a, b in (("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"')):
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("answers")
    p.add_argument("themes")
    p.add_argument("--id", default="id")
    p.add_argument("--text", default="text")
    a = p.parse_args()

    with open(a.answers, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if a.id not in (reader.fieldnames or []) or a.text not in (reader.fieldnames or []):
            sys.exit(f"Need columns {a.id} and {a.text}. Found: {', '.join(reader.fieldnames or [])}")
        answers = {}
        problems = []
        for row in reader:
            key = (row[a.id] or "").strip()
            if key in answers:
                problems.append(f"ID {key} appears twice in the answers")
            answers[key] = plain(row[a.text] or "")
    with open(a.themes, encoding="utf-8") as handle:
        data = json.load(handle)

    aside = set(data.get("set_aside", []))
    problems += [f"Set aside ID {i} doesn't exist" for i in sorted(aside - answers.keys())]
    usable = len(answers.keys() - aside)
    used, counts = set(), []
    for theme in data["themes"]:
        ids = set(theme["ids"])
        used |= ids
        problems += [f"{theme['name']}: ID {i} doesn't exist" for i in sorted(ids - answers.keys())]
        problems += [f"{theme['name']}: ID {i} was set aside" for i in sorted(ids & aside)]
        for quote in theme.get("quotes", []):
            source = answers.get(quote["id"], "")
            parts = [plain(x) for x in re.split(r"\[(?:…|\.\.\.)\]", quote["text"]) if x.strip()]
            at = 0
            for part in parts:
                found = source.find(part, at)
                if found < 0:
                    problems.append(f"{theme['name']}: quote isn't word for word in {quote['id']}: {part!r}")
                    break
                at = found + len(part)
            if quote["id"] not in ids:
                problems.append(f"{theme['name']}: quote from {quote['id']}, which isn't in the theme")
        real = len(ids & answers.keys() - aside)
        counts.append({"theme": theme["name"], "customers": real, "share_of_usable": round(real / usable, 4) if usable else None})
    print(json.dumps({"answers": len(answers), "usable": usable, "themes": sorted(counts, key=lambda c: -c["customers"]),
                      "not_in_any_theme": sorted(answers.keys() - aside - used), "problems": problems}, indent=2, ensure_ascii=False))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
