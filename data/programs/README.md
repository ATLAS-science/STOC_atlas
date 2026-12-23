# Programme files

One text file per meeting, `stoc<year>.txt`. These files are not copied by hand: `tools/import_dblp.py` writes them
from the records of the proceedings in dblp (the public dump, https://dblp.org/xml/).
`data/sources/kinds.tsv` says which records are talks or posters. `tools/add_programme.py` then adds the sessions,
chairs, keynotes, tutorials, panels, posters and journal papers from `data/programme/`. The file is named in `data/workshops.yaml` (field `program`).

## Format

One item per line. `|` separates the title from the people, `;` separates people.

```
# IWSBP 2022 (15th)
# source: https://www.informatik.uni-bremen.de/iwsbp/2022/program.php (fetched 2026-12-02)
# Corrections of the page are written here, one by one.
@session Session 1: Retiming | Chair One; Chair Two
Characterization of Feasible Retimings | Philip Chong; Robert K. Brayton
@keynote Title of the keynote | Speaker
@panel Title of the panel | Qiang Xu [moderator]; Panelist One; Panelist Two
```

- A line with no `@` is a **paper** of the workshop.
- `@industry`, `@demo`, `@poster`, `@journal`: an industry paper, a demonstration, a poster, a journal paper
  presented at the conference. They make co-author links like a paper, and every kind is counted apart.
  A line with no `@` becomes one of them when its session or its title says so ("Poster Session 2",
  "Live demonstration: ..."), or when the field `kinds` of `data/atlas.yaml` names its session.
- `@track industry Industry Track`: the lines below are industry papers of the "Industry Track" (this name is
  shown with each of them), until the next `@track`; `@track` alone goes back to the main part.
- `@keynote`, `@invited`, `@talk`, `@panel` are talks that are not papers.
  They are shown in the atlas, but they never change the paper numbers.
- `@session` starts a session and names its chairs (the part after `|` may be empty).
  Papers and talks below it belong to that session until the next `@session`.
- A role in square brackets: `[moderator]`, `[organizer]`. Chairs get the role `chair`.
- A fuller name in braces, when the printed one would be mixed up with another person:
  `C. Liu {C. L. Liu}` (printed "C. Liu", but this is C. L. Liu, not the C. Liu of 2003).
- Lines starting with `#` are comments.

## Rules

- Names are written "Given Surname", as printed. Names printed "Surname, Initial."
  are turned around ("Acosta, A.J." -> "A.J. Acosta").
- An obvious typo of the page is corrected, and the correction is written in a
  comment at the top of the file ("Sapatneker" -> Sapatnekar). Nothing else is changed.
- Affiliations, times and rooms are left out.
- Each file says where it was copied from and when (`# source:` line).
- Known gaps are written at the top of the file with the word `GAP`.

## People carry their dblp id

Every person is written `Name {Name Dblp<letters>}`, for example `Yu Wang {Yu Wang Dblpwxyuwangc}`. The page shows
"Yu Wang"; the part in braces is the dblp person id written in letters (digits 0-9 -> a-j, "/" -> x, "-" -> y).
So two people with one name (dblp has more than a hundred different "Yu Wang") stay two circles, and one person whose
name is printed in two ways stays one circle.

A chair or a speaker of a programme got a dblp id when only one author of STOC, or only one person in dblp, has the
name. The others are written as printed.
