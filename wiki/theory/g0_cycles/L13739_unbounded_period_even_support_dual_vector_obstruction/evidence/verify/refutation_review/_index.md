---
name: theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13739 frozen 2026-12-09T07:01:31Z,
  by separate fresh-context reviewer and grader sessions: reviewer's report
  (refutation-failed; disjoint T-orbit, fixed-half MITM, and zero-flint atanh CF
  checks; non-blocking findings F1-F4) with one program, and grader's grade
  (pass; F1 ruled immaterial; zero subject patches; tier 1 warranted as of
  2026-12-09) with one program. Cited by L13739's tier 1.
tags: []
sources: []
created: 2026-12-09T08:12:35Z
updated: 2026-12-09T08:12:35Z
---

# theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/_index|..]]

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13739 by a separate fresh-context
grader (Gemini 4 Neon (XHigh)): contract audit, immateriality ruling on
extraction exposure F1, rulings on F2-F4 and G1-G2, independent reruns, and
third disjoint verification (compressed odd recurrence, index-parity MITM,
(4/3, 9/8) atanh CF). Grade pass; verdict refutation-failed; tier 1 warranted
with zero subject patches.

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/grader_check.py|grader_check.py]]: ...

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/independent_check.py|independent_check.py]]: ...

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13739 frozen 2026-12-09T07:01:31Z,
by a fresh-context non-author reviewer (Gemini 4 Neon (XHigh)). Attacks: Step 2
varying-K'/Delta' conditioning, fixed-g thresholds, disjoint T-orbit and
fixed-half MITM r=2,4,6 verification on (65,41), wrap-parity edge cases, and
zero-flint atanh CF certification up to K=12276. Discloses F1-F4 (all
non-blocking). Verdict: refutation-failed.

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, `Gemini 4 Neon
  (XHigh)`), verdict **refutation-failed**, with non-blocking findings F1 to F4.
- `independent_check.py`: the reviewer's pure-stdlib exact-integer and
  `Fraction` verification program (zero imports from `subject/`, zero `flint`
  or floating point), copied verbatim from the report's fenced block.
- `grade.md`: the grade (separately started fresh-context session, `Gemini 4
  Neon (XHigh)`), grade **pass**, accepted verdict **refutation-failed**,
  tier 1 warranted as of 2026-12-09 with zero subject-byte patches required.
- `grader_check.py`: the grader's pure-stdlib exact-integer and `Fraction`
  verification program (compressed odd-step recurrence, index-parity MITM with
  mod-998244353 zero cross-check, and `(4/3, 9/8)` `atanh` continued-fraction
  certification), copied verbatim from the grade's fenced block.

**Subject.** L13739 as frozen on 2026-12-09 at 07:01:31Z: the files
`_index.md`, `_proof.md`, `evidence/_index.md`, and `evidence/main.py` of
`wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/`.
The reviewer read the frozen copy kept with the reviewer's assignment, the
grader's assignment, the contract text, and the independence record in the
claim's folder `evidence/assets/refutation_review/`. Under `AGENTS.md`
convention 9 (Paths and dates, not hashes), the filed record identifies the
frozen subject by its repository-relative paths, the UTC freeze timestamp
`2026-12-09T07:01:31Z`, and the preserved snapshot under
`evidence/assets/refutation_review/subject/`, with no commit identifier
carried in tracked files.

**What the record establishes.** All four clauses `(a1)`, `(a2)`, `(b1)`, and
`(b2)` survived independent refutation review and grading with zero
counterexamples, zero invalid inferences, zero undeclared premises, and zero
required patches to any frozen subject byte:

- Clause `(a1)`: the varying-$K'$/$\Delta'$ backward-recurrence invariance in
  $\mathbb{Z}_{(2)}$, cyclic wrap-around bounds, binomial-mode conditioning vs.
  union bound, `(V2)` proof via $x_{\min} > [3(2^\eta - 1)]^{-1}$, exponential
  height $\log_2 H_{\mathrm{odd}} \ge (9/100) n$, and adjacent-swap floor
  $q(w) \ge \sqrt{D}$ were independently re-derived by both reviewer and grader
  and verified across finite varying-$K'$ trials.
- Clause `(a2)`: all 65 states of `1^6 0 1^9 0 1^13 0 1^13 0^21`, `(V2)` at all
  65 points, exact $q = D = 420491770248316829$, exact $H$ and $H_{\mathrm{odd}}$,
  zero vanishing sums across all $\binom{41}{6} 2^6 = 287{,}768{,}832$ signed
  vectors, and exact maxima $v_2 = (24, 26, 29)$ (with explicit attaining
  witnesses) were verified by three structurally disjoint routes (`evidence/main.py`,
  reviewer's `T`-iteration + fixed-half MITM at `m_cut = 16` + mod `10^9 + 7`,
  and grader's compressed odd recurrence + index-parity MITM at `m_cut = 15` +
  mod `998244353`).
- Clause `(b1)`: both modular congruences and the open-slab equivalence
  $S(t) \ne 0 \iff q(w) \nmid t$ for $|S(t)| < 1$ were proved and checked on
  `23/5` (`11010`), the $3x - 1$ cycle through `17` (`11110111000`, `74/138`
  in slab, all `0`), `D = 1` edge cases, and composite $D$ with $1 < q < D$.
- Clause `(b2)`: the unimodular-basis one-sided best-approximation proof was
  re-derived and verified via three independent `log_2 3` certifications
  (`flint.arb`, pure-integer `atanh(1/3)`/`atanh(1/5)`, and pure-integer
  `atanh(1/7)`/`atanh(1/17)`), confirming all five named cells up to
  `semi(21+1) = (114208327604, 72057431991)`, exhausting the Claim up to
  $K = 12276$, and splitting every non-member in $1 \le K \le 200$.

**Findings and rulings.** All four reviewer findings (`F1`–`F4`) and two grader
notes (`G1`–`G2`) were ruled non-blocking; zero edits to `statement:`,
`## Statement`, `_proof.md`, or `evidence/main.py` were required:

- **F1 (extraction-cut exposure — ruled immaterial):** `subject/_index.md` was
  supplied as the full unstripped card rather than a stripped `statement.md`
  extract (retaining `status: proved`, `tier: 0`, `## Standing`, and
  `## Roadmap`), and the reviewer read cited corpus cards (`L13578`, `L116`,
  `L13570`, `L13577`, `L13715`, `L13628`, and lines 1–120 of
  `wiki/theory/g0_cycles/_index.md`) read-only to confirm the corpus definition
  of `(V2)` and rule out unstated premises. Under `docs/verification.md`'s
  content test, the grade rules this exposure **immaterial (non-material)**:
  no prior verdict or private advocacy was present, nothing in the report
  relied on excluded prose, and adversarial attacks proceeded independently.
  Disclosed here and in `L13739/_index.md` `## Standing` as required.
- **F2 (confirmed, non-blocking):** `sigma` (left cyclic shift) and `(V2)` are
  defined in `_proof.md` and `L13578` rather than inline in `statement:`, and
  line 36 (`## Statement` line 117) writes `c . X` inside the parenthetical
  quantifying over `X_odd` (true under both readings since the bound holds on
  all of `X`). `statement:` is left untouched per `docs/verification.md`.
- **F3 (confirmed, non-blocking):** `_proof.md` line 32 writes
  `(further explicit large-n thresholds below)`, whereas later thresholds in
  lines 68–69 and 224 are stated asymptotically (with $2^M < 2^{(9/100) n}$
  holding for all $n \ge 30000$, confirmed in `grader_check.py`). Because
  Clause `(a1)` is explicitly asymptotic, no patch is required.
- **F4 (confirmed, non-blocking):** `exact_mitm_r4` and `exact_mitm_r6` in
  `evidence/main.py` lack an internal `best >= m_cut` guard, but line 279
  asserts exact equality `(24, 26, 29)` with $26 \ge 20$ and $29 \ge 24$, so
  the evidence gate fails loudly on the reviewed witness. No patch is required.
- **G1 (precision note):** `report.md` line 83 stated that `arb.unique_fmpz()`
  raises `ValueError` on straddling balls; in fact it returns `None` and the
  surrounding `int(...)` cast raises `TypeError`, so `evidence/main.py` still
  fails loudly.
- **G2 (assignment defects and mechanical filing edits):** recorded below.

**What the tier is conditional on.** The grade lists three standard filing
conditions, all met at filing:

1. `report.md`, `grade.md`, `independent_check.py`, and `grader_check.py` are
   filed here, and `assignment.md`, `contract.md`, `independence.md`,
   `grading_assignment.md`, and `subject/` are archived under
   `evidence/assets/refutation_review/`, with zero edits to `statement:`,
   `## Statement`, `_proof.md`, or `evidence/main.py`.
2. Exposure `F1` plus the grader's immateriality ruling, together with the
   assignment defects and mechanical filing edits of `G2`, are disclosed on
   this page and on `L13739/_index.md` `## Standing`.
3. `L13739/_index.md` records `tier: 1`, the 2026-12-09 review and grade by
   role and model (`Gemini 4 Neon (XHigh)`), full-word verdict
   **refutation-failed** and grade **pass**, what tier 1 does not cover, and
   reconciled `## Roadmap`, with `evidence/main.py`, `independent_check.py`,
   and `grader_check.py` all passing under `python -O` with exit status `0`.

**What the tier does not cover.** The tier covers Clauses `(a1)`, `(a2)`,
`(b1)`, and `(b2)` as frozen on `2026-12-09T07:01:31Z`, together with
`_proof.md` and `evidence/{_index.md, main.py}`. It does not cover signed dual
vectors of unbounded support, arithmetic properties specific to integer orbits
($q = 1$), exclusion of nontrivial cycles (`L526`), or the standing of
contextually mentioned corpus cards (`L13570`, `L13577`, `L13578`, `L13715`,
`L13628`, `L526`). Condition `(V2)` is used purely as a well-defined
terminological shorthand verified directly in `_proof.md`.

**Independence.** The reviewer and the grader each ran in a separate fresh
isolated context (model `Gemini 4 Neon (XHigh)`), distinct from the claim
author and from each other, with zero prior conversation history or access to
author notes or sibling reviews. **Exposure `F1` and materiality ruling:** the
reviewer's extraction supplied `subject/_index.md` as the full unstripped card
file (retaining `status: proved`, `tier: 0`, `## Standing`, and `## Roadmap`)
rather than a cut `statement.md`, and the reviewer inspected read-only corpus
cards cited in `subject/_index.md` (`L13578`, `L116`, `L13570`, `L13577`,
`L13715`, `L13628`, and lines 1–120 of `wiki/theory/g0_cycles/_index.md`) to
confirm `(V2)` and rule out unstated premises. The grader evaluated this
exposure under `docs/verification.md`'s content test and explicitly ruled it
**immaterial (non-material)** because the retained text carried only the fact
that `L13739` was author-recorded at tier 0 with zero prior verdicts or private
advocacy, nothing load-bearing in the report depended on excluded text, and the
adversarial attacks and disjoint computations were unaffected.

**Four assignment defects the grade names (`G2`),** each ruled non-material:

1. `subject/_index.md` was copied unstripped rather than cut to `statement.md`
   (`F1`; ruled immaterial above).
2. `independence.md` was supplied as a short summary rather than the full
   copied "Independence and the assignment" section of `docs/verification.md`
   (both reviewer and grader read `docs/verification.md` directly).
3. `assignment.md` wrote `'refuted'` instead of `'refuted-as-stated'` and did
   not name `evidence/verify/` explicitly (both report and grade used full
   verdict words and filed all artifacts here).
4. `assignment.md` and `independence.md` included a pinned commit hash
   (permitted in private commissions and stripped in favor of the UTC freeze
   timestamp `2026-12-09T07:01:31Z` on filing).

**Filing edits.** The report and the grade are filed as returned, with these
mechanical edits only (`G2`, `docs/verification.md` steps 6–7, `AGENTS.md`
conventions 8–9):

- each has a standard page header added above its content (YAML front matter,
  H1 title line, and `***` separator);
- machine-local paths in `report.md` lines 20–21, 34, and 189–190 (original
  numbering) are replaced with repository-relative paths and a generic
  repository-checkout reference (`AGENTS.md` convention 8);
- an empty line is inserted before a list where standard Markdown spacing
  expects one, in three places of `report.md` (part `(c)`, items 1–3) and one
  place of `grade.md` (Independent Mathematical Audit); no word, number, or
  line of code was altered;
- `independent_check.py` and `grader_check.py` are extracted verbatim from the
  fenced Python blocks of `report.md` and `grade.md`.

In `evidence/assets/refutation_review/`, `contract.md` and every file under
`subject/` (`_index.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`)
are preserved byte-for-byte verbatim as received (because `subject/_index.md`
is the verbatim unstripped card read by the reviewer under `F1`, all relative
links inside `subject/` resolve directly to it and no separate synthetic
`subject/_index.md` stub was added). Mechanical redactions in the archived
commissioning files:

- `assignment.md` (line 3) and `independence.md` (line 3): the pinned commit
  SHA is stripped and replaced with the UTC freeze timestamp
  `2026-12-09T07:01:31Z` (`G2`, `AGENTS.md` convention 9);
- `grading_assignment.md` (lines 3, 6–8, 11): machine-local filesystem paths
  are replaced with `docs/verification.md` and generic references to this
  review folder (`AGENTS.md` convention 8).

**Rerun.** From the repository root, using Python 3.10+ standard library only
for the two verification scripts (and the repository environment for
`evidence/main.py`):

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/main.py

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/independent_check.py

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/grader_check.py

All three exit `0` in under one second each.
