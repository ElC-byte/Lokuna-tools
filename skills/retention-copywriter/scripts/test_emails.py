#!/usr/bin/env python3
"""Sends an email sequence to made-up customers on paper: who gets what, on which day, and what's wrong with the text.

python test_emails.py sequence.json customers.json

sequence.json   {"facts": {"amount": "$49"}, "per_customer": ["first_name"], "max_emails": 5, "max_words": 130,
                 "emails": [{"id", "subject", "body", "after": "trial_started", "day": 11,
                             "only_if": [], "not_if": [], "stop_if": ["paid"], "marketing": false}]}
customers.json  [{"name", "events": {"trial_started": 0, "paid": 9}, "must_get": [], "must_not_get": ["ending"]}]

"day" counts from the "after" event, and can be negative for something with a known date, such as a renewal.
only_if, not_if and stop_if look at what has happened by the day of sending, that day included.
Standard library only. The same file is in every Lokuna email skill.
"""
import json
import re
import sys

PUSHY = ["act now", "last chance", "don't miss out", "sad to see you go", "we miss you", "just checking in", "just following up", "circling back",
         "valued customer", "your request is being processed", "we apologize for any inconvenience", "at this time", "urgent", "final warning"]
MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
CLAIM = re.compile(rf"[$€£]\s?\d+(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?\s?%|{MONTH} \d{{1,2}}(?!\d)|\b\d+[- ](?:day|week|month|year|hour|minute)s?\b")


def simple(text):
    return re.sub(r"[-\s]+", " ", text.lower().replace("\u2019", "'")).replace("days", "day").replace("weeks", "week").replace("months", "month").replace("years", "year").replace("hours", "hour").replace("minutes", "minute")


def read_text(e, seq):
    found, facts = [], seq.get("facts", {})
    text = f"{e.get('subject', '')}\n{e['body']}"
    known = set(facts) | set(seq.get("per_customer", []))
    for name in sorted(set(re.findall(r"\{\{\s*([\w ]+?)\s*\}\}", text)) - known):
        found.append(f"placeholder nobody fills in: {name}")
    if re.search(r"\{(?!\{)[^{}]*\}(?!\})|\[[A-Z][^\]]*\](?!\()", re.sub(r"\{\{.*?\}\}", "", text)):
        found.append("a bracket left over from a draft")
    proven = {simple(x) for v in facts.values() for x in CLAIM.findall(str(v))}
    for claim in dict.fromkeys(CLAIM.findall(text)):
        if simple(claim) not in proven:
            found.append(f"not in your confirmed facts: {claim}")
    low = text.lower().replace("\u2019", "'")
    found += [f"pushy or empty phrase: {p}" for p in PUSHY if re.search(rf"\b{re.escape(p)}\b", low)]
    words, limit = len(e["body"].split()), seq.get("max_words", 130)
    if words > limit:
        found.append(f"{words} words, and the limit is {limit}")
    if len(e.get("subject", "")) > 60:
        found.append("subject is over 60 characters, so phones cut it off")
    links = len(re.findall(r"https?://|\{\{[^}]*(?:link|url)[^}]*\}\}", e["body"]))
    if links > e.get("max_links", 2):
        found.append(f"{links} links compete with each other")
    if e.get("marketing") and "unsubscribe" not in low:
        found.append("marketing email with no unsubscribe link")
    if "!" in e.get("subject", ""):
        found.append("exclamation mark in the subject")
    return found


def walk(person, seq):
    events, sent = person["events"], []
    for e in seq["emails"]:
        if e["after"] not in events:
            continue
        day = events[e["after"]] + e.get("day", 0)
        happened = {n for n, at in events.items() if at <= day}
        if all(x in happened for x in e.get("only_if", [])) and not happened & set(e.get("not_if", []) + e.get("stop_if", [])):
            sent.append((day, e["id"]))
    sent.sort(key=lambda s: s[0])
    got, wrong = [i for _, i in sent], []
    wrong += [f"should not get: {i}" for i in person.get("must_not_get", []) if i in got]
    wrong += [f"should get, but doesn't: {i}" for i in person.get("must_get", []) if i not in got]
    wrong += [f"{a[1]} and {b[1]} on the same day" for a, b in zip(sent, sent[1:]) if a[0] == b[0]]
    if len(sent) > seq.get("max_emails", 6):
        wrong.append(f"{len(sent)} emails, and the limit is {seq.get('max_emails', 6)}")
    return {"customer": person["name"], "gets": [f"day {d}: {i}" for d, i in sent], "problems": wrong}


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    seq, people = (json.load(open(p, encoding="utf-8-sig")) for p in sys.argv[1:])
    ids = [e["id"] for e in seq["emails"]]
    if len(ids) != len(set(ids)):
        sys.exit("Two emails have the same id")
    unknown = {i for p in people for i in p.get("must_get", []) + p.get("must_not_get", [])} - set(ids)
    if unknown:
        sys.exit(f"customers.json names emails that don't exist: {', '.join(sorted(unknown))}")
    text = {e["id"]: w for e in seq["emails"] if (w := read_text(e, seq))}
    walks = [walk(p, seq) for p in people]
    used = {g.split(": ", 1)[1] for w in walks for g in w["gets"]}
    never = [i for i in ids if i not in used]
    bad = sum(bool(w["problems"]) for w in walks)
    print(json.dumps({"ready": not text and not bad and not never, "emails": len(ids), "customers": len(people), "customers_with_problems": bad, "text_problems": text, "nobody_tested_these": never, "customers_walked": walks}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
