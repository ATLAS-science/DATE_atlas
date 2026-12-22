#!/usr/bin/env python3
"""Write the data of the workshops held together with DATE, one small atlas per workshop.

A workshop with its own organizers or programme committee and its own call for papers or posters is a meeting
of its own, so it gets a galaxy of its own in the joint atlas (and a page of its own here). DATE itself only
chooses which workshops are held; the workshop chooses its papers. A workshop that was held only together with
this conference has no repository of its own: it lives in a folder of this repository, for example duhde/ for
DUHDe, with its data in duhde/data/ and its page in docs/duhde/ (build: ATLAS_SUB=duhde). Its editions say
`host: date`, so in the joint atlas its galaxy lies inside the DATE galaxy.

Not made here:
- workshops that also met with other conferences (SCOPES, FMGALS, REES, TRUDEVICE, MEDIAN, AxC): they have
  repositories of their own;
- "Friday workshops" with invited talks only, without a committee or a call of their own.

It reads three tables in data/sources/:
  workshops.tsv          one row per workshop: id, short name, full name, what it is about, a note, its committee
  workshop-editions.tsv  one row per edition: workshop, year, its own number, dates, web page, what is missing
  workshop-papers.tsv    one row per programme item: workshop, year, kind, title, people, source
kind: paper, poster, demo, keynote, invited, talk, panel or session (a session line lists its chairs).
people: "Name#dblp-id" separated by ";" ("Name#" when dblp has no single person of that name); a role in square
        brackets after the name: "Name [moderator]#dblp-id".

Run:  python3 tools/import_workshops.py
It writes, for every workshop, <id>/data/atlas.yaml, workshops.yaml, programs/<id><year>.txt and the dblp ids
of its people at the end of <id>/data/people.yaml.
"""
import collections
import csv
import pathlib
import re

import yaml

from atlas_lib import name_key

REPO = pathlib.Path(__file__).resolve().parent.parent
SOURCES = REPO / "data" / "sources"
MARK = "# dblp ids, written by tools/import_workshops.py (do not edit by hand below this line)"
CONTACT = "ZGFuaWxhLmdvcm9kZWNreUBnbWFpbC5jb20="
ROLE = re.compile(r"\s*\[([a-z ]+)\]$")


def code(pid):
    """dblp id as letters, so that it can stand inside a name: '52/2402-2' -> 'Dblpfcxceacyc'."""
    return "Dblp" + "".join("abcdefghij"[int(c)] if c.isdigit() else "x" if c == "/" else "y" if c == "-" else c
                            for c in pid.lower() if c.isalnum() or c in "/-")


def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def table(name):
    """The rows of data/sources/<name>.tsv as dicts; lines that start with '#' are comments."""
    with open(SOURCES / f"{name}.tsv", encoding="utf-8", newline="") as f:
        lines = [r for r in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE) if r and not r[0].startswith("#")]
    return [dict(zip(lines[0], r + [""] * (len(lines[0]) - len(r)))) for r in lines[1:]]


def years_text(years):
    """[2015, 2016, 2017, 2019] -> '2015-2017, 2019'"""
    out, i = [], 0
    while i < len(years):
        j = i
        while j + 1 < len(years) and years[j + 1] == years[j] + 1:
            j += 1
        out.append(str(years[i]) if i == j else f"{years[i]}-{years[j]}")
        i = j + 1
    return ", ".join(out)


def main():
    host = {w["year"]: w for w in yaml.safe_load((REPO / "data" / "workshops.yaml").read_text(encoding="utf-8"))}
    editions, items = collections.defaultdict(list), collections.defaultdict(list)
    for e in table("workshop-editions"):
        editions[e["workshop"]].append(e)
    for r in table("workshop-papers"):
        items[r["workshop"], r["year"]].append(r)
    unknown = {k for k in items if k[1] not in {e["year"] for e in editions[k[0]]}}
    if unknown:
        raise SystemExit(f"items of editions that are not in workshop-editions.tsv: {sorted(unknown)}")
    total = 0
    shops = table("workshops")
    for w in shops:
        wid, short = w["workshop"], w["short"].split(" (")[0]
        sub = REPO / wid / "data"
        (sub / "programs").mkdir(parents=True, exist_ok=True)
        for old in (sub / "programs").glob("*.txt"):
            old.unlink()
        spellings = collections.defaultdict(collections.Counter)
        for e in editions[wid]:
            for r in items[wid, e["year"]]:
                for a in filter(None, r["people"].split(";")):
                    name, _, pid = a.rpartition("#")
                    if pid:
                        spellings[pid][ROLE.sub("", name)] += 1
        main_name = {p: min(c.items(), key=lambda x: (-x[1], x[0]))[0] for p, c in spellings.items()}
        pid_of = {}

        def person(a):
            name, _, pid = a.rpartition("#")
            role = ROLE.search(name)
            shown = ROLE.sub("", name)
            if pid:
                full = f"{main_name[pid]} {code(pid)}"
                pid_of[full] = pid
                shown = f"{shown} {{{full}}}"
            return shown + (f" [{role.group(1)}]" if role else "")

        eds = []
        for n, e in enumerate(sorted(editions[wid], key=lambda e: int(e["year"])), start=1):
            year, rows = int(e["year"]), items[wid, e["year"]]
            prog = f"{wid}{year}.txt" if rows else ""
            if rows:
                head = [f"# {short} {year}" + (f" ({ordinal(int(e['number']))} {short})" if e["number"] else "")
                        + f", held with DATE {year}"]
                head += [f"# source: {s} (read 2026-12-22)" for s in dict.fromkeys(
                    re.sub(r"^(https://(doi\.org/10\.4230/OASIcs\.\w+\.\d+|ceur-ws\.org/Vol-\d+|doi\.org/10\.1145/\d+)).*",
                           r"\1", r["source"]) for r in rows if r["source"])]
                if e["missing"]:
                    head.append(f"# not found yet: {e['missing']}")
                if not any(r["kind"] in ("paper", "poster", "demo", "industry", "journal") for r in rows):
                    head.append("# GAP: the programme names talks only, no papers or posters.")
                body = [f"{'' if r['kind'] == 'paper' else '@' + r['kind'] + ' '}{r['title']} | "
                        + "; ".join(person(a) for a in r["people"].split(";") if a) for r in rows]
                (sub / "programs" / prog).write_text("\n".join(x.rstrip() for x in head + body) + "\n", encoding="utf-8")
                total += sum(r["kind"] != "session" for r in rows)
            eds.append({"n": n, "year": year, "num": e["number"], "dates": e["dates"] or host[year]["dates"],
                        "place": host[year]["place"], "web": e["web"], "program": prog, "missing": e["missing"]})
        write_meta(w, short, eds, sub)
        write_people(sub, pid_of)
        print(f"{wid}: {sum(1 for e in eds if e['program'])} of {len(eds)} editions with a programme")
    print(f"{len(shops)} workshops, {total} papers, posters and talks")


def write_meta(w, short, eds, sub):
    wid, span = w["workshop"], years_text([e["year"] for e in eds])
    missing = [f"{e['year']}: {e['missing'] or 'the whole programme'}" for e in eds if e["missing"] or not e["program"]]
    gaps = "Not complete yet: " + "; ".join(missing) + "." if missing else "Every edition is complete."
    note = f"  {w['note']}\n" if w["note"] else ""
    quote = lambda s: yaml.safe_dump(s, default_style='"', width=1000, allow_unicode=True).strip()   # noqa: E731
    (sub / "atlas.yaml").write_text(
        f"# Settings of the {short} atlas. The workshop was held only together with DATE, so it has no\n"
        f"# repository of its own: it lives in the folder {wid}/ of the DATE atlas, and its page is docs/{wid}/\n"
        f"# (build: ATLAS_SUB={wid}). Made by tools/import_workshops.py.\n"
        f"id: {wid}\n"
        f"short: {quote(w['short'])}\n"
        f"name: {quote(w['name'])}\n"
        "edition_word: workshop\n"
        "repo: https://github.com/ATLAS-science/DATE_atlas\n"
        f"site: https://atlas-science.github.io/DATE_atlas/{wid}/\n"
        "intro: >-\n"
        f"  Every circle is a person who gave a paper, a poster or a talk at {short}, the {w['name']}:\n"
        f"  {w['about']}.\n"
        + note +
        "  It was held together with DATE, the conference Design, Automation and Test in Europe,\n"
        f"  in {span}, and had {w['committee']}.\n"
        "  A line joins two people who wrote a paper together; a thicker line means more joint papers.\n"
        "  The authors have the ids of dblp, the computer science bibliography, where dblp knows them.\n"
        "# e-mail for suggestions and corrections, coded (base64) so that robots do not collect it;\n"
        "# the page shows it only when the button \"Suggestions & corrections\" is pressed\n"
        f"contact_code: {CONTACT}\n"
        f"gaps: >-\n  {gaps}\n"
        "talks_note: >-\n"
        "  Keynotes, invited talks and panels are shown with a label and counted apart from the papers; turn them\n"
        "  off in the list “Show”.\n", encoding="utf-8")
    lines = [f"# All {short} workshops, held together with DATE, at the same place, in the same week.",
             "#",
             "# n        entry number here (1, 2, 3...); the workshop's own number, where known, is in the comment",
             "# year     year it took place",
             "# dates    the workshop's own day where known, else the days of the conference",
             "# place    city and country: the place of the conference that year",
             "# web      the page of the workshop or of its proceedings",
             "# program  the file in data/programs/ with its papers and talks (\"\" = not found yet)",
             "# checked  true when the programme was read on that page",
             "# host     the conference it was held together with: always DATE (date), so in the joint atlas",
             "#          its galaxy lies inside the DATE galaxy",
             ""]
    for e in eds:
        lines.append("- {n: %d, year: %d, dates: \"%s\", place: \"%s\", web: \"%s\", program: \"%s\", checked: %s, host: date}"
                     % (e["n"], e["year"], e["dates"], e["place"], e["web"], e["program"], str(bool(e["program"])).lower())
                     + f"   # {ordinal(int(e['num'])) + ' ' + short + ', ' if e['num'] else ''}with DATE {e['year']}")
    (sub / "workshops.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_people(sub, pid_of):
    path = sub / "people.yaml"
    text = path.read_text(encoding="utf-8") if path.exists() else (
        "# Our own checked decisions about people. Read by tools/build_atlas.py.\n"
        "# Most people here are dblp people (tools/import_workshops.py writes their dblp ids),\n"
        "# so write here only what dblp gets wrong.\n#\n"
        "# same:      these ids are ONE person\n# different: these ids are DIFFERENT people\n"
        "# info:      extra facts for one person\n\nsame: []\ndifferent: []\ninfo:\n")
    body = [f"  - {{id: {name_key(full)}, dblp: \"{pid}\"}}"
            for full, pid in sorted(pid_of.items(), key=lambda x: name_key(x[0]))]
    path.write_text(text.split(MARK)[0].rstrip() + "\n" + MARK + "\n" + "\n".join(body) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
