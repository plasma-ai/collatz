---
name: theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/grade_addendum
title: "Addendum to the grade of the refutation review of L13486"
desc: |
  Addendum to the grade of the review of L13486, by the same grader in
  the same role, in answer to one question from the commissioner: whether
  the evidence page's short description, which names the rank among the
  things checked, needs a correction after the grade's own. It does:
  correction C8, word for word, required for the tier; condition 1 of
  the grade is restated with it. Grade, verdict and tier are unchanged.
tags: []
sources: []
created: 2026-11-29T11:27:52Z
updated: 2026-11-29T11:27:52Z
---

# Addendum to the grade of the refutation review of L13486

***

The grader writes this addendum in the same role and under the same independence facts as the grade: a fresh-context grader, not the author and not the reviewer, model Claude Opus 5.5. For it, I reread the four files of `subject/` and ran one program, given at the end, in the grader's scratch folder. I opened nothing else.

## 1. Ruling on the `desc:` line

The line needs a correction, and **the correction is required for the tier**.

- The `desc:` field of `evidence/_index.md` says that the run checks "the rank" of the convergents.
- After C2 to C7 the run has no rank leg, so the field would be false.
- Even before C2 to C7, the field was false in substance, because the rank leg could never fail (finding F1).
- It is a coverage statement on the evidence page, and the grade treats such statements as claims. Condition 1 forbids every unlisted change to reviewed bytes, so leaving the field false would leave the record inconsistent.

The correction is **C8**. It lies outside the `statement:` field.

## 2. Correction C8, word for word

File: `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/_index.md`, front matter, field `desc:`. Each line below begins with the field's two-space indent.

Old line (it occurs once, both in the frozen file and after C2 to C4):
```text
  sampled windows: the window identity, the rank, contact and cross
```
New line (61 characters):
```text
  sampled windows: the window identity, the contact and cross
```

After C8 the field reads as follows. It still parses as YAML, and every line is at most 72 characters.
```text
desc: |
  Exact checks of the two-convergent criterion on integers that follow
  sampled windows: the window identity, the contact and cross
  determinant of the convergents, the bounds on the minor vector, the
  valuation and size of the cleared integer, three controls, and the
  table of the claim page.
```

## 3. Condition 1 and the rest of the grade

**Condition 1 now reads:** corrections C1 to C8 are made exactly as specified. The required corrections are C1 to C7 in the grade and C8 in this addendum.

- No other reviewed byte changes, with two exceptions:
  - O1 or O2, if they are made exactly as given in the grade;
  - the `updated:` timestamp in the front matter of a file that a correction changes, if the repository's convention sets it on edit. That field carries no claim the review assessed.
- The card discloses the corrected places as where the current text differs from the reviewed text.

**Other sentences checked.** I reread the subject for any other sentence that C2 to C7 leave false. After all corrections, every remaining mention of the rank in the evidence files is true:

- the search description in the `main.py` docstring;
- the search code;
- the new texts of C2, C4 and C5.

Nothing else in the subject speaks of the rank check:

- `_proof.md` mentions the rank only in its own proof and summary.
- Its Section 7 mentions the evidence only for the table, which is unaffected.
- The Statement section makes no statement about the evidence.

I found no other sentence to correct. The card's own front matter and other text outside the extraction were not in my reading, and I make no ruling on them.

**Nothing else in the grade changes.** The grade stays **pass**, the accepted verdict stays **refutation-failed**, and the tier 1 assertion of 2026-11-29 stands with condition 1 as amended here. C8 changes front matter only, so the corrected `main.py` still prints `ALL CHECKS PASS (24 checks)` in quick mode and `ALL CHECKS PASS (25 checks)` in the full run.

## Program

### apply_c8.py

This program runs on the scratch copies that `apply_corrections.py` of the grade produced.

Command:

    PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/own/apply_c8.py <the assignment folder>/subject <the grader's scratch folder>/corrected

```python
"""Check correction C8 on the evidence page's front matter.

The old line must occur exactly once in the frozen extraction and in the
copy already corrected by C2-C4. The new line must be at most 72
characters. The corrected front matter is parsed as YAML when a parser is
available, and every remaining line that mentions "rank" in the corrected
evidence files is printed for review.
"""

import sys
from pathlib import Path

frozen = Path(sys.argv[1])
corrected = Path(sys.argv[2])

OLD = "  sampled windows: the window identity, the rank, contact and cross\n"
NEW = "  sampled windows: the window identity, the contact and cross\n"

ok = True
for label, path in (("frozen", frozen / "evidence/_index.md"),
                    ("after C2-C4", corrected / "evidence___index.md")):
    found = path.read_text().count(OLD)
    print(f"{label}: old line found {found} time(s)")
    ok &= found == 1
text = (corrected / "evidence___index.md").read_text().replace(OLD, NEW)
(corrected / "evidence___index.md").write_text(text)
longest = max(len(line) for line in NEW.splitlines())
print(f"new line length: {longest}")
ok &= longest <= 72
front = text.split("---\n")[1]
try:
    import yaml

    desc = yaml.safe_load(front)["desc"]
    print(f"parsed desc: {desc!r}")
except ImportError:
    print("no YAML parser available; front matter not parsed")
print("front matter after C8:")
print(front, end="")
for name in ("evidence___index.md", "evidence__main.py"):
    for number, line in enumerate((corrected / name).read_text().splitlines(), 1):
        if "rank" in line.lower():
            print(f"{name}:{number}: {line}")
print("C8 APPLIES" if ok else "C8 DOES NOT APPLY")
```

Output (exit status 0):
```
frozen: old line found 1 time(s)
after C2-C4: old line found 1 time(s)
new line length: 61
parsed desc: 'Exact checks of the two-convergent criterion on integers that follow\nsampled windows: the window identity, the contact and cross\ndeterminant of the convergents, the bounds on the minor vector, the\nvaluation and size of the cleared integer, three controls, and the\ntable of the claim page.\n'
front matter after C8:
name: theory/g1_tower/L13486_consecutive_convergent_criterion/evidence
desc: |
  Exact checks of the two-convergent criterion on integers that follow
  sampled windows: the window identity, the contact and cross
  determinant of the convergents, the bounds on the minor vector, the
  valuation and size of the cleared integer, three controls, and the
  table of the claim page.
tags: []
sources: []
created: 2026-11-29T09:02:13Z
updated: 2026-11-29T09:02:13Z
evidence___index.md:36: has rank m, which clause (i) proves of every convergent degree, and
evidence___index.md:65: and the clauses themselves rest on the proof. The rank statement of
evidence__main.py:17: has rank m and its vector of signed maximal minors gives a coprime pair
evidence__main.py:32:    min(m + ceil(n/2), n). The rank of T_m is not tested: the search
evidence__main.py:33:    above admits a degree only when T_m has rank m.
evidence__main.py:170:         if fmpz_mat(rows).rank() < m:
C8 APPLIES
```
