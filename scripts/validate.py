#!/usr/bin/env python3
"""Validate Russia Evidence Archive CSV datasets. Stdlib only.

Checks: files parse, required fields non-empty, IDs unique, foreign keys
(episode_id, source_ids, claim_id) resolve, dates sane, controlled
vocabularies, no unflagged TODO/placeholder text. Empty source_ids are
reported as warnings (known citation debt), not silently passed.
Exit 0 = no errors (warnings allowed), 1 = errors.
"""
import csv, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = os.path.join(ROOT, "data")
errors, warnings = [], []

def load(name):
    path = os.path.join(DATA, name)
    if not os.path.exists(path):
        errors.append(f"{name}: missing file"); return []
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for i, r in enumerate(rows, 2):
        for k, v in r.items():
            if v and re.search(r'\b(TODO|TBD|XXX|lorem ipsum)\b', v, re.I):
                errors.append(f"{name}:{i} unflagged placeholder in {k}")
    return rows

def require(name, rows, fields):
    for i, r in enumerate(rows, 2):
        for f in fields:
            if not (r.get(f) or "").strip():
                errors.append(f"{name}:{i} required field {f} empty")

def unique(name, rows, field):
    seen = {}
    for i, r in enumerate(rows, 2):
        v = r.get(field, "")
        if v in seen: errors.append(f"{name}:{i} duplicate {field} {v} (first line {seen[v]})")
        seen[v] = i
    return set(seen)

def vocab(name, rows, field, allowed):
    for i, r in enumerate(rows, 2):
        if r.get(field) not in allowed:
            errors.append(f"{name}:{i} {field}={r.get(field)!r} not in {sorted(allowed)}")

episodes = load("episodes.csv"); chron = load("chronology.csv")
bib = load("bibliography.csv"); claims = load("claims.csv")
disputed = load("disputed.csv"); inst = load("institutions.csv")
gloss = load("glossary.csv"); corr = load("corrections.csv")

require("episodes.csv", episodes, ["episode_id","title_id","title_en","period_start","period_end","status","archive_status","archive_page"])
require("chronology.csv", chron, ["event_id","episode_id","date_label","date_certainty","event_en","event_id_text"])
require("bibliography.csv", bib, ["source_id","citation_full","episodes_used","verification_status"])
require("claims.csv", claims, ["claim_id","episode_id","claim_en","claim_id_text","evidence_class","verification_status"])
require("disputed.csv", disputed, ["claim_id","positions","our_wording","status"])
require("institutions.csv", inst, ["institution_id","name_en","type","function_summary","episodes"])
require("glossary.csv", gloss, ["term","definition_en","definition_id","episode_first_used"])
require("corrections.csv", corr, ["correction_id","date","target","reason"])

ep_ids = unique("episodes.csv", episodes, "episode_id")
unique("chronology.csv", chron, "event_id")
bib_ids = unique("bibliography.csv", bib, "source_id")
claim_ids = unique("claims.csv", claims, "claim_id")
unique("institutions.csv", inst, "institution_id")
unique("glossary.csv", gloss, "term")
unique("corrections.csv", corr, "correction_id")

vocab("chronology.csv", chron, "date_certainty", {"exact","approx","traditional","disputed"})
vocab("bibliography.csv", bib, "verification_status",
      {"verified-full","verified-partial","abstract-only","unverified"})
vocab("claims.csv", claims, "evidence_class",
      {"strong","chronicle-tradition","open-question","interpretation","not-concludable"})
vocab("claims.csv", claims, "verification_status",
      {"verified","partially-verified","unverified","disputed","corrected"})
vocab("episodes.csv", episodes, "archive_status", {"ready-unpublished","published"})

def check_sources(name, rows):
    for i, r in enumerate(rows, 2):
        ids = [s for s in (r.get("source_ids") or "").split(";") if s]
        if not ids:
            warnings.append(f"{name}:{i} no source_ids (citation debt)")
        for s in ids:
            if s not in bib_ids:
                errors.append(f"{name}:{i} source_id {s} does not resolve")

for name, rows in [("chronology.csv", chron), ("claims.csv", claims), ("institutions.csv", inst)]:
    check_sources(name, rows)
    for i, r in enumerate(rows, 2):
        ep = r.get("episode_id") or ""
        if ep and ep not in ep_ids:
            errors.append(f"{name}:{i} episode_id {ep} does not resolve")
for i, r in enumerate(disputed, 2):
    if r["claim_id"] not in claim_ids:
        errors.append(f"disputed.csv:{i} claim_id {r['claim_id']} does not resolve")
for i, r in enumerate(bib, 2):
    for ep in r["episodes_used"].split(";"):
        if ep not in ep_ids:
            errors.append(f"bibliography.csv:{i} episodes_used {ep} does not resolve")
for i, r in enumerate(chron, 2):
    try:
        a, b = int(r["date_start"]), int(r["date_end"])
        if a > b: errors.append(f"chronology.csv:{i} date_start {a} > date_end {b}")
        if not (500 <= a <= 2100 and 500 <= b <= 2100):
            errors.append(f"chronology.csv:{i} implausible year {a}-{b}")
    except (ValueError, TypeError):
        errors.append(f"chronology.csv:{i} non-integer dates {r['date_start']!r}/{r['date_end']!r}")
for i, r in enumerate(episodes, 2):
    page = os.path.join(ROOT, r["archive_page"])
    # Evidence pages unlock per episode after broadcast; only published
    # episodes must have their page present in the repository.
    if r["archive_status"] == "published" and not os.path.exists(page):
        errors.append(f"episodes.csv:{i} archive_page {r['archive_page']} missing")

counts = {n: len(r) for n, r in [("episodes",episodes),("chronology",chron),
    ("bibliography",bib),("claims",claims),("disputed",disputed),
    ("institutions",inst),("glossary",gloss),("corrections",corr)]}
print("Row counts:", counts)
for w in warnings: print("WARNING:", w)
for e in errors: print("ERROR:", e)
print(f"{len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
