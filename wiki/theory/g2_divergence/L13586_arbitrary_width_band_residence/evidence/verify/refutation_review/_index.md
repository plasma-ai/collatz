---
name: theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13586 frozen 2026-12-09T05:47:22Z,
  by separate fresh-context reviewer and grader sessions: reviewer's report
  (refutation-failed; disjoint forward-horizon exact-rational verification;
  three evidence findings outside statement) with one program, and grader's
  grade (pass; tier 1 asserted as of 2026-12-09 on five conditions including
  16 word-for-word evidence corrections outside statement) with one program.
  Cited by L13586's tier 1.
tags: []
sources: []
created: 2026-12-09T06:48:00Z
updated: 2026-12-09T06:48:00Z
---

# theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/_index|..]]

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13586 by a separate fresh-context
grader (Gemini 4 Neon (XHigh)): assignment and contract checks (two
immaterial defects), weakest-step re-derivation, reruns of frozen evidence
and reviewer code, independent 100-bit and 22,590-case exact check, rulings
on F1-F3 with 16 word-for-word evidence corrections outside statement. Grade
pass; verdict refutation-failed; tier 1 asserted as of 2026-12-09.

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review/grader_check.py|grader_check.py]]: ...

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review/independent_check.py|independent_check.py]]: ...

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13586 (arbitrary fixed-width band
residence), frozen 2026-12-09T05:47:22Z, by a fresh-context non-author
reviewer (Gemini 4 Neon (XHigh)). Attacks: full re-derivation of Lemmas
1-2, Steps 1-5, and clause (b); disjoint forward-horizon exact-rational
stress test across 19,712 tight-X cases and 4 negative probes; audit of
ancillary evidence (findings F1-F3 outside statement). Verdict:
refutation-failed.

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Gemini 4 Neon
  (XHigh)), verdict **refutation-failed**, with findings F1 to F3.
- `independent_check.py`: the reviewer's exact-arithmetic verification and
  adversarial stress-test program, copied verbatim from the report's fenced
  block.
- `grade.md`: the grade (separately started fresh-context session, Gemini 4
  Neon (XHigh)), grade **pass**, accepted verdict **refutation-failed**,
  tier 1 asserted as of 2026-12-09 on five conditions.
- `grader_check.py`: the grader's exact-arithmetic verification program,
  copied verbatim from the grade's fenced block.

**Subject.** L13586 as frozen on 2026-12-09 at 05:47:22Z: the `statement:`
field and the Statement section of
`wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/_index.md`,
and the files `_proof.md`, `evidence/_index.md`, and `evidence/main.py` of
the same claim folder. One helper file, `tools/core/harness.py`, was copied
beside the frozen evidence so `main.py` could run in isolation. The reviewer
read an extraction of exactly these, kept with the reviewer's assignment,
the grader's assignment, and the two contract texts in the claim's folder
`evidence/assets/refutation_review/`. Under `AGENTS.md` convention 9 (Paths
and dates, not hashes), the filed record identifies the frozen subject by
its repository-relative paths, the UTC freeze timestamp
`2026-12-09T05:47:22Z`, and the preserved snapshot under
`evidence/assets/refutation_review/subject/`, with no commit identifier
carried in tracked files.

**What the record establishes.** Both clauses (a) and (b) survived the
review: no counterexample, no invalid inference, and no unstated premise was
found by either the reviewer's or the grader's independent re-derivations.
Clause (a) is proved unconditionally and effectively for all real widths
`W > 1` and all positive-integer orbits of `O`; clause (b) is proved
conditionally on `H1`. The proof is purely mathematical, consumes zero
claims of the corpus and zero external theorems, and does not rely on
`evidence/main.py`. Both the reviewer (`independent_check.py`, 19,712 tight
exact cases and 4 negative probes) and the grader (`grader_check.py`,
100-bit non-terminated starts, multi-band chains, straddling widths,
22,590 exhaustive tight-band cases, and 36,126 clause-(b) checks) verified
every lemma and inequality in exact integer and rational arithmetic via the
unconditional forward horizon `32^j > 27^j (x + 1)^3`.

**Findings and rulings.** All three findings lie strictly outside the
`statement:` field, inside the non-load-bearing files `evidence/main.py`
and `evidence/_index.md`. The grade accepts all three as required edits on
which tier 1 depends and supplies 16 word-for-word patches (F1.1–F1.4,
F2.1–F2.3, F3.1–F3.9), all of which have been applied and verified:

- **F1 (accepted, required):** `evidence/main.py` claimed to verify Lemma 1
  and Lemma 2(i)–(iii) along tested orbits, but omitted Lemma 2(i) and
  Lemma 1's Syracuse equivalence while computing `gs` from Lemma 2(ii)'s
  backward recurrence, making Lemma 2(iii) sub-checks tautological (proven
  by `grader_check.py` with `gs[-1] = 10000` and `0`). Fixed by patches
  F1.1–F1.4 adding forward-horizon `g_forward(x)` cross-checks, explicit
  Lemma 2(i) checks at every step including `x = 1`, and Lemma 1 Syracuse
  equivalence checks.
- **F2 (accepted, required):** `evidence/_index.md` claimed item 2 verified
  `N = 0`, zero/single-visit stretches, and `m = 1` (`W = 3/2`), whereas
  `main.py` checked only one scalar float and tested stretches only at
  `W >= 2` (`m >= 2`) and `N >= 2`. Fixed by patches F2.1–F2.3 adding exact
  stretch-level boundary checks for `m = 1` (`W = 1 + 10^-9`, `3/2`),
  `N = 0`, `N = 1`, and tight `9 -> 7`.
- **F3 (accepted, required):** `evidence/_index.md` described `main.py` as
  running exact integer checks while `main.py` used IEEE-754 floats and an
  inflated `x_cap`. Fixed by patches F3.1–F3.9 switching band construction
  and clause-(a) evaluation (`clause_a_exact_ok`) to exact `Fraction`
  arithmetic with tight `x_cap = bands[-1][1]`.

**What the tier is conditional on.** The grade states five conditions, all
satisfied at filing:

1. All 16 word-for-word evidence corrections (F1.1–F1.4, F2.1–F2.3,
   F3.1–F3.9) are applied to `evidence/main.py` and `evidence/_index.md`
   and disclosed on the claim card.
2. Zero edits are made to the `statement:` field, `## Statement`, or
   `_proof.md`.
3. The durable verification record (`report.md`, `grade.md`,
   `independent_check.py`, `grader_check.py`, and the frozen extraction in
   `evidence/assets/refutation_review/`) is filed here, identifying the
   subject by repository-relative paths, freeze timestamp
   `2026-12-09T05:47:22Z`, and preserved snapshot (in accordance with
   `AGENTS.md` convention 9, without embedding a commit SHA in tracked
   files), and naming the reviewer and grader by role and model
   (`Gemini 4 Neon (XHigh)`) only.
4. On this checkout with the applied corrections, `evidence/main.py` (full
   and `--quick`), `independent_check.py`, and `grader_check.py` all run
   under `python -O` and exit `0`.
5. Standing and Roadmap are reconciled on the claim card, `depends_on` is
   empty, and `L13569`'s live constants at `W = 8` (`m = 6`,
   `5(m + 1) = 35`, additive constant `24` in section 2 of its proof and
   `27` in its statement) match the non-load-bearing cross-check label kept
   in `evidence/`.

**What the tier does not cover.** The tier covers the reviewed `statement:`
field, `## Statement`, `_proof.md`, and the repaired `evidence/_index.md`
and `evidence/main.py`. It does not cover other sections of the claim card
outside the reviewed extraction (What it says, What it does not give, What
was on file and what is new, Roadmap), nor does it verify `L13569`, which
lay outside the blind review and grading read sets. Clause (b) is certified
strictly as a conditional implication assuming `H1`.

**Independence.** The reviewer and the grader each ran in a separate fresh
context (model `Gemini 4 Neon (XHigh)`), distinct from the author and from
each other, given only their own assignment and the frozen extraction. No
Standing, Significance, Roadmap, or tier text was included in `subject/`.
Zero excluded text reached the reviewer or grader (only general agent
instructions carrying no mathematics and nothing about this claim were in
context); zero exposure occurred and no materiality cure was needed.

**Two assignment defects the grade names,** each ruled non-material:

- **Minor defect A:** `assignment.md` recorded the exact UTC freeze
  timestamp `2026-12-09T05:47:22Z` without naming a pinned commit SHA.
  Ruled non-material because the reviewer read only the immutable frozen
  extraction `subject/` rather than a changing working tree.
- **Minor defect B:** Section 5 of `assignment.md` named a staging draft
  filename instead of explicitly naming the final durable home
  `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/`.
  Ruled non-material because all verification artifacts were preserved in
  full inside `report.md` and filed here.

**Filing edits.** The report and the grade are filed as returned, with
these mechanical edits only:

- each has a standard page header added above its title (YAML front matter,
  title line, and `***` separator);
- an empty line is inserted before a list where the page format requires
  one, in two places of `report.md` (part (c), Weakest Steps 1 and 3),
  neither inside a program.

No word, number, or line of code inside `report.md` or `grade.md` was
altered. Both `independent_check.py` and `grader_check.py` were extracted
verbatim from their fenced blocks.

In `evidence/assets/refutation_review/`, `contract.md`, `independence.md`,
and every file under `subject/` are preserved verbatim, with one mechanical
addition and one mechanical redaction:

- `subject/_index.md` is added per `docs/verification.md` step 6 so
  relative links from the kept extraction resolve cleanly inside the
  snapshot;
- machine-local checkout and staging paths in `assignment.md` (lines 42–44)
  and `grading_assignment.md` (line 29) are replaced by generic references
  to this review folder and the frozen checkout to comply with `AGENTS.md`
  convention 8.

**Rerun.** From the repository root, with the repository environment:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 uv run --no-sync python -O \
        wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review/independent_check.py

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 uv run --no-sync python -O \
        wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review/grader_check.py

Both scripts use the Python standard library only, read no files, write no
files, finish in a few seconds, and exit `0` with `SUMMARY: 0 failures`.
