---
name: theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13493 as frozen on
  2026-11-29: the reviewer's report (verdict refutation-failed; its
  findings disclosures or cosmetic) with its four programs, and the
  separate grader's grade (pass; tier 1 asserted as of 2026-11-29, as a
  theorem conditional on a published theorem whose proof the library has
  not verified; five optional corrections, word for word) with its
  programs; both by fresh-context sessions named by role and model; the
  record L13493's tier 1 cites.
tags: []
sources: []
created: 2026-11-29T11:44:49Z
updated: 2026-11-29T11:44:49Z
---

# theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/_index|..]]

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/certified_numerics.py|certified_numerics.py]]: ...

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/chains_independence.py|chains_independence.py]]: ...

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/compare_copies.py|compare_copies.py]]: ...

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13493, by a separately
started fresh-context grader (Claude Opus 5.5): assignment and contract
checks, a re-derivation of the proof, reruns of the frozen evidence and
the reviewer's programs, checks by primitives of its own, a ruling from
the library's card on the one sentence the reviewer could not check,
and five optional corrections word for word. Grade pass; accepted
verdict refutation-failed; tier 1 asserted as of 2026-11-29, as a
theorem conditional on the published theorem, on the conditions it
lists.

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/grader_checks.py|grader_checks.py]]: ...

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13493 (windows whose hop
lengths increase), examined 2026-11-29 by a fresh-context reviewer
(Claude Opus 5.5), not the author. Attacks: the application of the
published theorem clause by clause against the library's pages, the
count of profiles computed exactly, the proof's identities on windows
read off forward orbits, the independence lemma with its hypothesis
weakened, and the clause for one hop by exhaustive search. Findings are
disclosures or cosmetic, none in the statement field or the proof's
steps. Verdict: refutation-failed.

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/short_windows_search.py|short_windows_search.py]]: ...

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/windows_forward.py|windows_forward.py]]: ...

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F11.
- `certified_numerics.py`, `windows_forward.py`,
  `chains_independence.py` and `short_windows_search.py`: the reviewer's
  four programs, as in the report's fenced blocks. Each uses the
  standard library only and runs on its own, with the arguments the
  report gives.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-29 on its five
  conditions.
- `grader_checks.py`: the grader's own checks, by arithmetic that
  neither the author nor the reviewer used.
- `compare_copies.py`: the grader's helper, which compares copies of the
  reviewer's programs with the report's fenced blocks.

**Subject.** L13493 as frozen on 2026-11-29 at 10:26:36Z: the
`statement:` field and the Statement section of
`wiki/theory/g1_tower/L13493_increasing_hop_window_count/_index.md`,
and the files `_proof.md`, `evidence/_index.md` and `evidence/main.py`
of the same claim folder, with the library's two pages that state the
published theorem,
`library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1.md`
and `definitions.md` of the same folder. The reviewer read an
extraction of exactly these. It is kept, with the reviewer's
assignment, the grader's assignment and the two contract texts they
were given, in the claim's folder `evidence/assets/refutation_review/`.
The two library pages are kept there under `subject/premises/` with
`.txt` added to their names, so that their links, which are written for
the library, are not read as links of this wiki; their text is
unchanged. The folder `grader_only/` keeps, in the same way, the
library's card of the source, which the grader was given and the
reviewer was not.

**What the record establishes.** The statement and its proof survived
the review, as a theorem conditional on the published theorem: no
counterexample, no invalid inference, no unstated hypothesis and no
consumed claim was found, by the reviewer or by the grader's own
re-derivation. The published theorem is applied exactly as the
library's pages state it, clause by clause. No finding concerns the
`statement:` field or a step of the proof:

- F1: the Statement section did not repeat that the result is
  conditional on the published theorem; the `statement:` field does.
- F7 and F11: an incomplete account, in section 12 of the proof page,
  of where two conditions enter, and two symbols used twice.
- F8: one sentence of section 8 spoke of how the source proves its
  theorem and of a qualification on the library's card. The reviewer
  did not have the card. The grader, who did, found the sentence partly
  supported by the library and partly the author's own unverified
  reading of the source. It carried no part of the proof.
- F9: two legs of the evidence held by construction.
- F10, for information: no admissible window with two or more hops is
  known, so the claim may be vacuous. It is an upper bound and is true
  in either case.

The grade gives five corrections (C1 to C5), each word for word, and
depends on none of them. All five are made; the claim page lists them
under "Where the text differs from the reviewed text".

**What the tier is conditional on.** The claim is a theorem conditional
on Theorem 3.1 of Evertse and Ferretti (2013) as published. The library
holds that theorem at read status claims checked: its statement was
compared with the print, and its proof was not verified, by the library
or by this review. The grade makes this its first condition.

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author requested
the review and built the extraction and both assignments. Each session
was shown, unasked, a general instruction file for agents that carries
no mathematics and nothing about this claim. The reviewer disclosed it,
and also its general knowledge of the literature on the Subspace
Theorem; the grader ruled both immaterial.

**Three assignment defects the grade names,** each ruled immaterial.

- The two library pages were given whole, not cut to the statement and
  the read status. One paragraph of the first names this claim as a
  consumer and gives its parameters. Every value in it is also on the
  proof page, and nothing in the report could only have come from it.
- The source's card was not given to the reviewer, although one
  sentence of the proof page relied on it. That is finding F8.
- The assignment gave the freeze time and named no revision. The
  extracted evidence program prints what the frozen checkout's prints.
  One condition of the grade was left to the author for this reason and
  has been met from the history: the change to the theorem's library
  page that names this claim added that paragraph and changed nothing
  in the statement or the read status.

**Filing edits.** The report and the grade are filed as written, with
these mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- in the report, the five machine-local paths of its command lines are
  replaced by `<the frozen checkout>`;
- in the report, the file name of the general instruction file is
  removed from the one sentence that gave it;
- an empty line is inserted before a list in eighteen places of the
  report and five of the grade, where the page format needs one. No
  word changes.

The programs are copied unchanged from the fenced blocks of the report
and of the grade.

The kept extraction is unchanged apart from the names of the three
library pages. One page is added to its folder, `subject/_index.md`,
which was not part of the text the reviewer read: the kept proof page
and evidence page link to the claim card by the relative paths they had
in the claim's folder, and that page is where those links arrive.

**Rerun.** From the repository root, each program of this folder runs
as `uv run --no-sync python <its path>`, with the arguments the report
or the grade gives, and exits 0 when its checks hold. The longest,
`windows_forward.py`, takes about half a minute. `compare_copies.py`
takes the path of `report.md` and this folder.
