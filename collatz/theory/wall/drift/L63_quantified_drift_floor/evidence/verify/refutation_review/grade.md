---
name: theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/grade
title: 'Grade: L63 (quantified drift floor), refutation-charge whole-claim review'
desc: |
  Grade of the L63 refutation-charge whole-claim review as of 2026-09-18 by
  a separately spawned fresh-context session (Claude Fable
  5.1): contract and independence checks with the content test, extraction
  fidelity against the frozen revision, the grader's own exact-arithmetic
  spot-check, reruns of the author evidence, the reviewer's code and the
  planted controls; grade PASS, verdict refutation-failed warranted, tier 1
  asserted with filing conditions.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T13:45:00Z
---

# Grade: L63 (quantified drift floor), refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; received only the grading assignment;
delegated nothing; received no messages during grading. As the non-blind
grader I read, beyond the report and the frozen subject, the L63 card body as
of 2026-09-18 (Standing, Adversarial standing, Roadmap) and the L31, L29, L44
and L10 ledger rows, to make the verifier-quotation check and to resolve the
reviewer's Limitations 1-3.

- **Report graded:** "L63 (quantified drift floor): refutation-charge
  whole-claim review", reviewer a fresh-context session (Claude Fable 5.1),
  filed as `report.md` in
  `collatz/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/`,
  with the reviewer's code and transcripts (under `work/` beside it at
  grading time; filed flat in that folder): `independent.py`,
  `residue_fix.py`, `planted_a.py`, `planted_b.py`, `planted_a.py.log`,
  `planted_b.py.log`.
- **Subject:** as of 2026-09-18 (a read-only worktree that held the
  repository as it stood on that date, clean), paths
  `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`
  (statement field, Conventions and Scope paragraphs),
  `collatz/theory/wall/drift/L63_quantified_drift_floor/_proof.md`,
  `collatz/theory/wall/drift/L63_quantified_drift_floor/evidence/_index.md`,
  `collatz/theory/wall/drift/L63_quantified_drift_floor/evidence/main.py`,
  and row L63 of `collatz/standing.md`. `depends_on` is empty; no premise
  statement fields or premise standing rows exist.
- **Extraction fidelity:** I diffed the extraction's `_proof.md`,
  `evidence/_index.md` and `evidence/main.py` against the committed files
  of 2026-09-18 (identical) and the extracted statement field
  against the frozen front matter (identical); the Conventions and Scope
  paragraphs match the card body as of 2026-09-18. The reviewer read the
  frozen subject.
- **Grader's own checks:** `grader_spot.py`, filed in the folder named
  above (`python3 grader_spot.py`, about 42 s; exact `Fraction` arithmetic for
  every inequality the claim states, floats only for the two classical
  margins). Written from the statement and proof, not from the reviewer's or
  the author's code.

## 1. Contract check: met

Every required part is present under an identifiable heading:

- Subject block (`## Subject`): reviewer role and model, independence facts,
  frozen revision, repository-relative paths for statement, proof, evidence
  and standing row, exact claim scope and convention, code location and rerun
  instructions for both the reviewer's code and the author's evidence.
- Independence section (`## Independence`): separation from authorship,
  material allowed and read, frozen subject unchanged (HEAD still resolves,
  clean), no excluded communication or search exposure.
- (a) Restatement: all five clauses restated with quantifiers, the per-window
  distinctness hypothesis where used, conventions and scope.
- (b) Checklist verdicts: an explicit verdict or explicit inapplicability for
  each of the seven canonical modes, each of the twelve named patterns, the
  Collatz-specific 2-adic item, and the two neighboring disciplines. No item
  is silent.
- (c) Weakest steps: three re-derived (the cap, the log chain, the
  linear-decay exclusion).
- (d) Strongest attack: the headline constant attacked in the claim's own
  units, with the reason it failed; the secondary attack on the (v) gloss.
- (e) Dependencies: the empty `depends_on` derived from the frozen bytes; the
  four mentions (L44, L29, L31, L10) classified as terminology, re-derived
  aside, derivation target, and informative, none consumed; standing row
  read as of 2026-09-18.
- Numbered findings (four), verdict written in full (refutation-failed),
  Limitations (seven), Independence facts.

The ten "Attacks run" are serious: an additive-form identity route distinct
from the author's product route; exhaustive sweeps over all starts to
`n_0 <= 200000` at every distinct-window cut rather than four chosen rides;
the cap in its own units to `k = 1500` exactly and `10^6` in floats; two
planted controls; the equality census of the cap; the full equality set of the
mirror boundary.

## 2. Independence check: met

- The report's disclosures: fresh context, no messages, no delegation, read
  set limited to the extraction, the two law pages and three `tools/` files;
  the card's Standing, Adversarial standing, History and Roadmap text, other
  cards, research pages, `evidence/verify/` folders, reviews and grades not
  read; no tree search.
- Content test: I searched the report for material that exists only in the
  excluded card body (the `n_0 <= 30000` and `k <= 5000` sweeps, L111, L259,
  the two door names, the golden-mean realizer solver, the phrase
  "Adversarial standing") and for the ids of other cards that cite L63
  (L134, L189, L271, L325, L326). None appears. Every number and id in the
  report traces to the extraction (the seed 401659 is at `main.py` line 193;
  the proof line numbers cited, 39, 47, 61, 83, 114 and 131, are correct) or
  to the reviewer's own computation.
- The reviewer's `independent.py` imports `tools.collatz_c` and
  `tools.c_step` from the worktree; `tools/` was in the allowed set.
- No exposure was disclosed and none is evident. No materiality ruling is
  needed.

## 3. Mathematical check

I did not take the verdict on trust. Evidence rerun and the two most
load-bearing steps re-derived, plus the witnesses of the two substantive
findings:

- **Author evidence rerun** from the frozen worktree with
  `PYTHONPATH=<worktree>` (`<worktree>` the read-only worktree of the
  repository as it stood on 2026-09-18): `python3 main.py --quick` gives
  `ALL CHECKS PASS (30 checks)`, exit 0, 0.16 s; `python3 main.py` gives
  `ALL CHECKS PASS (41 checks)`, exit 0, 1.24 s. Both match the report and
  the index's stated timings.
- **Reviewer code rerun:** `independent.py` reproduces the report's numbers
  (max `P/C = 1`, min headline margin 0.2123, min (iii) slack 0.1185,
  equality `k` set `{1, 3}`, `p = 196` crossing, mirror equality set
  `{(2^a, a)}`) and exits 1 on exactly the one line the report's Limitation 7
  names (the reviewer's own residue conjecture `n = 1 mod 2^{2m+1}`, which
  is the class of the length-`3m+1` prefix); `residue_fix.py` confirms the
  correct class `n = 1 mod 4^m` for `m <= 7` and the itinerary
  `(100)^12 101 000` of `2^25 + 1`. The failing line tests no sentence of the
  claim. Planted controls: `planted_a.py` differs from the frozen `main.py`
  only at lines 128 and 131 (constant weakened from `1/2` to `1/4`) and its
  log ends `ALL CHECKS PASS (41 checks)`; `planted_b.py` differs only at
  line 81 (`2i - 1` to `2i + 1`) and fails exactly the tightness leg. Both as
  the report says.
- **Load-bearing step 1, the cap (ii) and its headline constant.** Hand: the
  `i` smallest of `k` distinct odd positives have maximum at least `2i - 1`,
  and `x -> 1 + 1/(3x)` decreases, so `P_p <= C(k_p)` with equality only on
  `{1, 3, ..., 2k - 1}`. Machine, exact: `C(k)^6 <= LB(e^3) k` for
  `1 <= k <= 3000` (LB from 20 series terms); minimum margin
  `1/2 + (1/6) log k - log C(k)` is 0.2123 at `k = 1`; identity (i) at every
  cut and `P_p <= C(k_p)` at every cut before the first repeated odd value
  for all `n_0 <= 6000` (300 steps), max ratio exactly 1, equality only at
  `k in {1, 3}`. The orbit of 3 attains `128/81 = C(3)` at `k = 3` with odd
  values `(3, 5, 1)`; at `k = 4` the value 1 repeats and
  `P = 512/243 > C(4) = 2816/1701`, so nothing is claimed there.
- **Load-bearing step 2, the log chain and the (iv) exclusion.** Hand: for
  `k >= 2`, `E_p <= S_k/3 <= (1 + H_{k-1}/2)/3 <= 1/2 + (1/6) log(k - 1)`;
  `k = 1` gives `1/3`. Machine: `H_m <= 1 + log m` for `m <= 200000`; the
  S-chain margin `1/2 + (1/6) log k - S_k/3` has minimum exactly `1/6` at
  `k = 1` over `k <= 200000`. The (iii) integer certificate
  `3^{6k} n_0^6 k LB(e^3) >= 2^{6e}` holds at every cut with `k >= 1` on the
  rides of 27, 703 and 871, whose windows are distinct. With `k_p <= p` the
  floor `D_p >= -(log n_0 + 1/2)/log 6 - log p/(6 log 6)` excludes any
  linearly decaying prefix discrepancy on an orbit with no repeated value;
  `1 - 3 alpha = -0.1606 < 0`, equivalent to `8 > 6`.
- **Clause (v):** on all `3n - 1` orbits `n_0 <= 3000`, 200 cuts, exactly:
  `P^- <= 1`, `P^- < 1` iff `k >= 1`, the mirror identity, `M_p >= 1/n_0`,
  strict when `k >= 1`; the orbit of 8 runs `8, 4, 2, 1` with `M_3 = 1/8`.
- **Finding 1 witness confirmed:** orbit of 1 at `p = 6` has
  `(k, e) = (2, 4)`, `M_6 = 9/16 < 27/40 = 1/C(2)`. The reviewer's severity
  (low, not load-bearing) is right: the sentence carries (ii)'s hypothesis
  through the words "of (ii)" and the Scope paragraph, and the proof's own
  wording restricts it to divergent orbits.
- **Finding 2 confirmed:** `(4/3)^6 = 5.62 > e^{3/2} = 4.48`, so an exact
  `C(k)^6 <= LB(e^3) k` leg would catch the `1/4` plant at `k = 1`; the
  frozen harness has no such leg and passes the plant. Harness-coverage
  matter only; the constant rests on the proof.
- **Findings 3 and 4** are wording matters in the Conventions sentence and
  proof line 114; I agree with their severities.

The verdict refutation-failed is warranted: no clause of the frozen statement
is false, no load-bearing step is unproved, and no checklist mode is present.

## 4. Reviewer's limitations resolved by the grader

- **Limitation 2 (L31):** L31's statement as of 2026-09-18, clause
  (iii)(c), reads "a divergent orbit has liminf alpha_k >= log 2 / log 6"
  for the charter map C with `alpha_k = a(k)/k` the C-side odd density.
  L63 (iii) yields `liminf k_p/p >= alpha` on every positive orbit with
  no repeated value, which contains the divergent orbits (L29 (i)). The
  phrase "refining the liminf edge (L31 terrain) and deriving it" is
  accurate.
- **Limitation 1 (L44, L29, L10):** L44 defines `D`, `M` and `alpha` with the
  same conventions (`alpha = log 2/log 6`, `M = 3^k/2^e`); L29 (i) states the
  bounded-iff-eventually-periodic dichotomy with pairwise distinct values on
  a divergent orbit; L10 concerns the verified value floor. The terrain
  labels are correct and none is consumed.
- **Limitation 3 (assignment text "k_p = 4"):** an assignment defect, not a
  subject defect. The frozen proof (line 61) and evidence say `k_p = 3`, and
  exact arithmetic confirms it (above). The reviewer read the frozen bytes
  and was not misled; immaterial to the grade.
- **Verifier-quotation check (grader's):** the card's Standing paragraph
  describes an earlier review and says plainly that no record of it is
  retained and it confers no tier; the front-matter tier is 0. Consistent
  with the frozen standing row. The Adversarial-standing sentence
  "`C(k)^6/k` stays below 5.62 for all `k <= 5000` (attained at `k = 1`)"
  agrees with `(4/3)^6 = 5.6187`.

## Grade: PASS

The report meets the full contract, its independence record is intact, and
its verdict refutation-failed is warranted by the checks above.

## Tier assertion: tier 1

This is a refutation-charge whole-claim review with verdict
refutation-failed and grade PASS. Under the tier law, this PASS is the tier-1
acceptance of L63 as stated on 2026-09-18 (statement field with its
Conventions and Scope paragraphs, proof, and evidence). L63 has no Lean
declaration (empty `lean` field), so tier 2 is not in question and no
clean-checkout Lean gate condition applies.

Conditions for the acceptance to be relied on at filing:

1. The durable record is filed under
   `collatz/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/`
   with the report, this grade, and the reviewer's code and transcripts
   (`independent.py`, `residue_fix.py`, `planted_a.py`, `planted_b.py`, the
   two `.log` files), identifying the subject by date (2026-09-18) and the
   paths above. The record's index states that `independent.py` exits 1 as
   run because of the reviewer's own mis-stated residue conjecture (its
   `mod 2^{2m+1}` line), that every check of the claim's own sentences in it
   passes, and that `residue_fix.py` holds the corrected class
   `n = 1 mod 4^m`; the file is not silently edited to exit 0.
2. `independent.py` and `residue_fix.py` insert the machine-local path of
   the review worktree on `sys.path`. At filing this is replaced by an
   ordinary `PYTHONPATH` or repository-relative
   import as mechanical path maintenance, visible in version control, with
   no mathematical check changed.
3. The card records the reviewer (fresh-context session, Claude Fable 5.1)
   and the grader (separately spawned fresh-context session, Claude
   Fable 5.1) by role and model, cites this grade, and asserts no tier of its
   own; the ledger and standing table are regenerated; the Standing
   paragraph and the Roadmap item "Tier 1 needs a retained record" are
   reconciled in the same change.
4. Dependency reading at filing: `depends_on` is empty and no ledger row is
   consumed as a premise, so no premise standing can go stale; the filing
   confirms that the live `depends_on` is still empty.
5. If the author adopts Finding 1's wording repair (adding "on windows with
   distinct odd values" or "on divergent orbits" to the last sentence of
   (v)), the card's standing line must say that the reviewed text as of
   2026-09-18 differs from the current text at that sentence; the
   acceptance is of the frozen text. Findings 2-4 are harness-coverage and
   wording improvements the author may make separately; none changes the
   reviewed mathematics.
