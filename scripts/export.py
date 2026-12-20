#!/usr/bin/env python3
"""Exporter la base de données académique (BibTeX + profile.yaml) en JSON/CSV.

Lit   : LaurentPerrinet_publications.bib, LaurentPerrinet_talks.bib, data/profile.yaml
Écrit : exports/{publications,talks}.{json,csv} + profile.json

Les JSON conservent tous les champs (abstracts, tous les urls_*) ; les CSV sont
aplatis pour les tableurs/formulaires (listes jointes par « ; », abstracts exclus).
Les entrées de gabarit (template, template_pres) ne sont pas des œuvres réelles :
elles sont exclues des exports.

Usage : make export   (ou .venv/bin/python scripts/export.py)
"""
import csv
import json
import sys
from pathlib import Path

import bibtexparser
import yaml
from bibtexparser.bparser import BibTexParser
from bibtexparser.customization import convert_to_unicode

ROOT = Path(__file__).resolve().parent.parent
EXPORTS = ROOT / "exports"

# Gabarits bib (pas des publications/communications réelles) — exclus des exports.
TEMPLATE_KEYS = {"template", "template_pres"}

PUB_CSV_COLS = ["key", "entrytype", "title", "authors", "year", "date", "venue",
                "doi", "keywords", "grants", "projects", "url"]
TALK_CSV_COLS = ["key", "title", "authors", "date", "time_start", "event",
                 "location", "keywords", "grants", "projects", "url"]


def load_bib(path):
    with open(path, encoding="utf-8") as f:
        parser = BibTexParser(common_strings=True)
        parser.customization = convert_to_unicode
        parser.ignore_nonstandard_types = False
        return bibtexparser.load(f, parser=parser)


def parse_authors(author_str):
    """'Perrinet, Laurent U and Grimaldi, Antoine' -> ['Laurent U Perrinet', ...]."""
    authors = []
    for s in (author_str or "").split(" and "):
        s = s.strip()
        if not s:
            continue
        if "," in s:
            last, _, first = s.partition(",")
            names = first.split()
        else:
            parts = s.split()
            last = parts.pop()
            names = parts
        authors.append(" ".join(names + [last.strip()]).strip())
    return authors


def split_list(s):
    return [x.strip() for x in (s or "").split(",") if x.strip()]


def entry_urls(e):
    """Tous les champs de lien : url, url_*, hal/arxiv/biorxiv, preprint."""
    return {k: v for k, v in e.items()
            if k == "url" or k.startswith("url_")
            or k in ("hal", "arxiv", "biorxiv", "preprint")}


def pub_record(e):
    venue = (e.get("journal") or e.get("journaltitle")
             or e.get("booktitle") or e.get("publisher") or "")
    rec = {
        "key": e["ID"],
        "entrytype": e["ENTRYTYPE"],
        "title": e.get("title", ""),
        "authors": parse_authors(e.get("author") or e.get("editor") or ""),
        "year": e.get("year", ""),
        "date": e.get("date", ""),
        "venue": venue,
        "doi": e.get("doi", ""),
        "keywords": split_list(e.get("keywords", "")),
        "grants": split_list(e.get("grants", "")),
        "projects": split_list(e.get("projects", "")),
        "urls": entry_urls(e),
    }
    for opt in ("subtitle", "abstract", "note"):
        if e.get(opt):
            rec[opt] = e[opt]
    return rec


def talk_record(e):
    rec = {
        "key": e["ID"],
        "title": e.get("title", ""),
        "authors": parse_authors(e.get("author") or e.get("editor") or ""),
        "date": e.get("date", ""),
        "time_start": e.get("time_start", ""),
        "event": e.get("booktitle", ""),
        "location": e.get("location", ""),
        "keywords": split_list(e.get("keywords", "")),
        "grants": split_list(e.get("grants", "")),
        "projects": split_list(e.get("projects", "")),
        "urls": entry_urls(e),
    }
    for opt in ("doi", "abstract", "note"):
        if e.get(opt):
            rec[opt] = e[opt]
    return rec


def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def write_csv(path, records, columns):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        w.writeheader()
        for r in records:
            row = {}
            for k in columns:
                v = r.get(k, "")
                if k == "url":
                    v = r.get("urls", {}).get("url") or next(iter(r.get("urls", {}).values()), "")
                if isinstance(v, list):
                    v = "; ".join(str(x) for x in v)
                row[k] = v
            w.writerow(row)


def main():
    EXPORTS.mkdir(exist_ok=True)
    pubs = [pub_record(e) for e in load_bib(ROOT / "LaurentPerrinet_publications.bib").entries
            if e["ID"] not in TEMPLATE_KEYS]
    talks = [talk_record(e) for e in load_bib(ROOT / "LaurentPerrinet_talks.bib").entries
             if e["ID"] not in TEMPLATE_KEYS]
    profile = yaml.safe_load((ROOT / "data" / "profile.yaml").read_text(encoding="utf-8"))

    write_json(EXPORTS / "publications.json", pubs)
    write_json(EXPORTS / "talks.json", talks)
    write_json(EXPORTS / "profile.json", profile)
    write_csv(EXPORTS / "publications.csv", pubs, PUB_CSV_COLS)
    write_csv(EXPORTS / "talks.csv", talks, TALK_CSV_COLS)

    print(f"publications : {len(pubs)} | talks : {len(talks)} | profile : {len(profile)} sections")
    print(f"gabaris exclus : {sorted(TEMPLATE_KEYS)}")
    print(f"écrit dans {EXPORTS}/ : " + ", ".join(sorted(p.name for p in EXPORTS.iterdir())))


if __name__ == "__main__":
    sys.exit(main())