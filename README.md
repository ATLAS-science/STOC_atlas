# STOC Authors Atlas

**Open the atlas: https://atlas-science.github.io/STOC_atlas/**

A map of the people of **STOC, the ACM Symposium on Theory of Computing**. The *theory of computing* asks which tasks
a computer can solve quickly and which it cannot. A simple example: it is easy to check a filled-in Sudoku, but it seems
much harder to fill in an empty one. Nobody has yet proved that it must be harder. This is the famous question
"P or NP", and it was put at STOC in 1971, in the paper of Stephen Cook.

- Every circle is a person who took part in STOC.
- A line joins two people who wrote a paper together. A thicker line means more joint papers.
- People linked by a chain of co-authors (a co-author of a co-author, and so on) form a *group*.
  The colours show the largest groups.

Click a circle to see the person's STOC papers and co-authors.
Type a name or a word of a title in the search box.

## One series, one name

STOC meets every year since 1969, and its short name never changed. In some years it is a part of FCRC, the big joint
meeting of ACM conferences; in 2016 its workshop day was shared with SoCG, the symposium on computational geometry.
Each of these conferences keeps its own programme and its own book of papers, so only the works of STOC are here.
The common plenary talks of FCRC belong to all its conferences and are not counted here.
Since 2017 the meeting is called *STOC Theory Fest*: besides the papers it has invited talks, tutorials and workshops.

## What is inside

The meetings of 1969-2026. The exact numbers of the current build are in [`data/stats.json`](data/stats.json).

- **Papers** of the proceedings.
- **Programmes**: sessions with the papers in them, keynotes, invited talks, prize lectures, tutorials, panels and
  session chairs for 1992-1995, 1997-2002 and 2004-2026.
- **Workshops** with organizers of their own are atlases of their own: see [WORKSHOPS.md](WORKSHOPS.md).

## Where the data come from

- [dblp](https://dblp.org/db/conf/stoc/), the computer science bibliography (dump of 2026-12-23, licence CC0).
  dblp gives every author an id of their own, so two people with the same name stay two circles.
- [Crossref](https://www.crossref.org/): the years were compared with it on 2026-12-23; no paper is missing in dblp.
- The programmes: the pages of the conference, https://acm-stoc.org/, and the tables of contents of dblp.
  Each file in `data/programs/` names its source.

## What is missing

- The sessions and session chairs of 1969-1991, 1996 and 2003.
- The session chairs of 2019 and the sessions of the second half of that programme.

Do you know something that is missing or wrong? Press "Suggestions & corrections" on the page, or open an
[issue](https://github.com/ATLAS-science/STOC_atlas/issues).
