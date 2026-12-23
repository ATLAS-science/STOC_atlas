"""Write the programme files of the STOC atlas from dblp.

STOC is the ACM Symposium on Theory of Computing, held every year since 1969. Every meeting has one book of papers.

The papers are not copied by hand: they come from dblp, which lists every paper with its authors and
gives every author a *dblp person id* ("pid"). Two people with the same name have different pids
(dblp prints them "Yi Li 0002", "Yi Li 0003"), so the pid tells people apart better than the name.

Input files (made once; the first one is not kept in this repository):
  --dblp   one line per dblp record (https://dblp.org/xml/), TAB-separated: year, dblp key, dblp type, title,
           authors, pages, link, book. Authors are "Name#pid" joined by ";". The book is conf/stoc/<year>
           (conf/stoc/STOC1 ... STOC27 for 1969-1995).
  data/sources/kinds.tsv         key, kind, year, pages, title: the records that are not research papers. The kind is
           keynote, invited, talk (a tutorial), or skip (a correction to an earlier paper, not shown).

Run:  python3 tools/import_dblp.py --dblp dblp-stoc.tsv && python3 tools/add_programme.py
It writes data/programs/stoc<year>.txt and the dblp ids of all people at the end of data/people.yaml.

How a person is written in a programme file: "Yu Wang {Yu Wang Dblpwxyuwangc}".
The page shows the name as dblp prints it, without the number ("Yu Wang").
The part in braces is the person's id: the name plus the dblp pid written in letters
(digits 0-9 -> a-j, "/" -> x, "-" -> y). So every dblp person is exactly one circle.
"""
import argparse
import collections
import html
import pathlib
import re

from atlas_lib import DATA, PROGRAMS, config, name_key, title_key

MARK = "# dblp ids, written by tools/import_dblp.py (do not edit by hand below this line)"
CONF = config()["id"]
SUFFIX = re.compile(r"\s+\d{4}$")          # dblp homonym number: "Wei Zhang 0015"
BOOK = re.compile(r"^conf/stoc/(?:((?:19|20)\d\d)|STOC(\d+))$")
AUTHORS = {          # a paper that dblp lists without its authors; they are taken from Crossref
    "conf/stoc/FortnowS89": "Lance Fortnow#f/LanceFortnow;Michael Sipser#s/MichaelSipser"}
ABSTRACT = re.compile(r"[\s:.]*\((poster )?ab\w*t( only)?\)?(?=\W|$)", re.I)      # "(abstract only)": the kind "poster" says it
SRC = DATA / "sources"
READ = "2026-12-23"


def code(pid):
    """a dblp person id in letters: "67/2499-3" -> "Dblpghxcejjyd" """
    table = {"/": "x", "-": "y", **{str(i): "abcdefghij"[i] for i in range(10)}}
    return "Dblp" + "".join(c if c.isalpha() else table.get(c, "y") for c in pid.lower())


TITLES = {}      # title as dblp has it -> corrected title
TWINS = {            # two different papers of one meeting with the same title: the authors are added to the second one
    "conf/stoc/BafnaHKL22": "Hypercontractivity on high dimensional expanders (the paper of Bafna, Hopkins, Kaufman and Lovett)"}


def clean_title(t):
    t = re.sub(r"<[^>]+>", "", html.unescape(t)).strip().replace("|", "/")
    t = ABSTRACT.sub("", re.sub(r"\s+", " ", t)).strip()
    if t.endswith(".") and not t.endswith(".."):
        t = t[:-1]
    if t[:1] in ("@", "#"):
        t = "\u200b" + t     # a title may not start like a command or a comment
    t = TITLES.get(t.strip().rstrip("."), t)
    return t


def year_of(f):
    """the year of the conference of a record, None when it is not a work of STOC"""
    m = BOOK.match(f[7])
    return (int(m.group(1) or 0) or 1968 + int(m.group(2))) if m and f[2] != "proceedings" else None


def first_page(f):
    m = re.match(r"\d+", f[5])
    return int(m.group()) if m else 10 ** 6


def read_tsv(path):
    return [(ln.split("\t") + [""] * 8)[:8] for ln in pathlib.Path(path).read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("# ")]


def kinds():
    """dblp key -> kind, for the records that are not full papers"""
    return {f[0]: f[1] for f in read_tsv(SRC / "kinds.tsv")}


class People:
    """Writes the authors of a record as "Name {Main Name Dblp...}" and remembers their dblp ids."""

    def __init__(self, lines):
        spell = collections.defaultdict(collections.Counter)
        for f in lines:
            for a in html.unescape(f[4]).split(";"):
                name, _, pid = a.rpartition("#")
                if pid:
                    spell[pid][SUFFIX.sub("", name).strip()] += 1
        self.main = {pid: min(c, key=lambda n: (-c[n], n)) for pid, c in spell.items()}
        self.pid_of = {}

    def write(self, authors):
        out = []
        for a in html.unescape(authors).split(";"):
            name, _, pid = a.rpartition("#")
            shown = SUFFIX.sub("", name).strip()
            if pid:
                full = f"{self.main[pid]} {code(pid)}"
                self.pid_of[name_key(full)] = pid
                shown = f"{shown} {{{full}}}"
            if shown and shown not in out:
                out.append(shown)
        return out


def write_ids(path, pid_of, mark=MARK):
    """the dblp id of every person, after the decisions made by hand"""
    head = path.read_text(encoding="utf-8").split(mark)[0].rstrip() if path.exists() else ""
    if not re.search(r"(?m)^info:", head):
        head += "\n\ninfo:"
    body = [f'  - {{id: {k}, dblp: "{pid_of[k]}"}}' for k in sorted(pid_of)]
    path.write_text(head.lstrip() + "\n" + mark + "\n" + "\n".join(body) + "\n", encoding="utf-8")
    print(f"{path}: {len(body)} dblp ids")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dblp", required=True)
    args = ap.parse_args()
    kind = kinds()
    lines = [f for f in read_tsv(args.dblp) if year_of(f) and kind.get(f[1]) != "skip"]
    for f in lines:
        f[4] = AUTHORS.get(f[1], f[4])
    who = People(lines)
    by_year = collections.defaultdict(list)
    for f in lines:
        by_year[year_of(f)].append(f)
    for year, recs in sorted(by_year.items()):
        head = [f"# STOC {year}",
                f"# source: https://dblp.org/db/conf/stoc/ (dblp XML dump https://dblp.org/xml/, read {READ})"]
        body, left, seen = [], [], set()
        for f in sorted(recs, key=lambda f: (first_page(f), f[1])):
            title = TWINS.get(f[1]) or clean_title(f[3])
            title = re.sub(r"\s*\((keynote|tutorial|invited (talk|paper))\)$", "", title, flags=re.I)
            if title_key(title) in seen:
                left.append(f"# listed twice, kept once: {title}")
                continue
            seen.add(title_key(title))
            mark = f"@{kind[f[1]]} " if f[1] in kind else ""
            body.append(f"{mark}{title} | {'; '.join(who.write(f[4]))}")
        head.append("# GAP: no sessions or session chairs (the proceedings list the papers only).")
        (PROGRAMS / f"{CONF}{year}.txt").write_text("\n".join(head + left + body) + "\n", encoding="utf-8")
        print(f"{CONF}{year}.txt: {len(seen)} works, {len(left)} left out")
    write_ids(DATA / "people.yaml", who.pid_of)


if __name__ == "__main__":
    main()
