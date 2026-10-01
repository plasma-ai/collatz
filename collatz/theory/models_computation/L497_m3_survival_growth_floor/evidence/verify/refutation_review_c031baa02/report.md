---
name: theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/report
title: L497 refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L497 at revision c031baa02 by a
  fresh-context session (Claude Fable 5.1): the breakpoint partition, the
  block rule, shift monotonicity, the chaining step and the exponent
  algebra re-derived; blocks, certificate constants and floors to k = 720
  recomputed by structurally different routes; fifteen planted controls;
  verdict refutation-failed, five findings, none a counterexample or an
  unproved load-bearing step.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# L497 refutation-charge whole-claim review

***

Verdict: **refutation-failed** (written in full; the opposite verdict
is refuted-as-stated). Part (e) fails under the current ledger reading
and passes under the prospective one; see (e).

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts
  are in the Independence section below.
- Frozen subject revision: `c031baa02` (full id
  `c031baa02d081bfea059f8ada763a69f98a3db02`), read from a read-only
  worktree of that revision, checked out at exactly this commit; the
  commit resolves.
- Extraction folder read: the frozen extraction of L497 at `c031baa02`,
  holding `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L47_statement.md`,
  `premises/L48_statement.md`, `premises/L498_statement.md`,
  `standing_rows.md`.
- Repository-relative paths the extraction was taken from, as the
  files name them:
  - `collatz/theory/models_computation/L497_m3_survival_growth_floor/_index.md`,
    statement field (card lines 14-44; `statement.md` says "L497
    statement field (frozen at c031baa02)", status proved, tier 0,
    depends_on L47, L48, L498) and the Conventions and Scope paragraphs
    (card lines 87-126). The extraction also carried the card's Area
    frame, How to verify, Standing, Roadmap and Research paragraphs.
  - `collatz/theory/models_computation/L497_m3_survival_growth_floor/_proof.md`
    (112 lines; page name
    `theory/models_computation/L497_m3_survival_growth_floor/_proof`).
  - `collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/_index.md`
    and `.../evidence/main.py` (305 lines; imports `Checker` and
    `evidence_parser` from `tools`).
  - Premise statement fields, frozen at `c031baa02`: L47
    (`theory/models_computation/L47_survival_sturmian_cocycle`), L48
    (`theory/models_computation/L48_b_blindness_theorem`), L498
    (`theory/models_computation/L498_m3_survival_upper_bound`).
  - `collatz/standing.md` rows for L47, L48, L497, L498 at `c031baa02`.
- Frozen subject unchanged: `_proof.md`, `evidence/_index.md` and
  `evidence/main.py` in the extraction are byte-identical to
  `git show c031baa02:<path>` (compared by exit status only). The
  statement body in `statement.md` equals card lines 14-44 after
  whitespace normalization and removal of the 13-character YAML key
  that opens line 14; the Conventions and Scope block equals card lines
  87-126 and is contained in the extraction's longer conventions
  section. No card file was opened or printed.
- Exact claim scope and convention: T-form shortcut maps
  T_{m,b}(n) = n/2 (n even), (mn+b)/2 (n odd), at (m,b) in
  {(3,+1),(5,+1)} with the b = -1 remark by b-blindness; survival is
  L47's coefficient domination m^{a_i} > 2^i for all i <= k; N_m(k) is
  the number of length-k survivor words; theta' = log_m 2,
  f(j) = floor(j theta'), s_j = f(j) - f(j-1) for j >= 1 (so s_1 = 0),
  P(d) = {d theta'}; every circle comparison reduced to 2^{d-e} versus
  m^{f(d)-f(e)}; blocks evaluated at each cell's left breakpoint
  displaced right (letter i is 1 iff y = i-1-c is -1 or P(y) > P(-1));
  colsum_e(w) counts L-step paths from excess e over w with moves
  e -> e + v_i - w_i staying >= 0.
- Excluded by the assignment and not read: `evidence/verify/`
  (`iv_l437.py`, `iv_survival.py`, `N_counts.json`, `run.py`,
  `_index.md`), the L497 card file itself, every other card, research
  pages, reviews and grades, the live ledger. Disclosed by the
  assignment: `evidence/_index.md` links `verify/`; in fact it carries
  a seven-line paragraph describing that folder (see Independence).
- Independent reasoning: this report. Independent code (scratch, to be
  preserved by the integrator if wanted as a leg):
  `collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/`
  - `indep_blocks.py` (blocks by visiting index; ~6 min),
  - `indep_colsums.py` (dominance DP, explicit matrix products, brute
    force; certificate constants; ~17 s),
  - `indep_counts.py` (counts from the raw survival definition; floors
    to k = 720; chaining; transfer identity; uniform (iii) at small L;
    ~57 s),
  - `clause_iv_and_word.py` (clause (iv) arithmetic; s_1 convention),
  - `terras_check.py` (class reading, k <= 12, four rigs),
  - `discontinuity_check.py` (adjacent-cell letter flips),
  - `display_precision.py` (exact brackets for the Scope display),
  - `planted_controls.sh` and `mutants/` (mutated copies of the
    author's `main.py`; the extraction was never modified).
  Rerun: from the repository root, `uv run --no-sync python <script>`
  (`uv run --no-sync sh planted_controls.sh` for the mutants; the
  scripts resolve the evidence folder from their own location). Every
  script exits 0 on success except `planted_controls.sh`, which exits 1
  because one mutant is an equivalent rule and stays green by design
  (explained under attack 4.3); the `[MISMATCH] FINDING PROBE` line in
  `indep_colsums.py` is finding 4 and is not exit-determining.
- Author evidence rerun verbatim from the extraction with the
  worktree's `tools/` on `PYTHONPATH`, Python 3.13.12:
  `python3 main.py --quick` exit 0, `ALL CHECKS PASS (29 checks)`,
  0.16 s wall; `python3 main.py` exit 0, `ALL CHECKS PASS (29 checks)`,
  6.4 s wall (card: ~0.10 s and ~7.0 s).

## Independence

- Fresh context: this session received only the assignment text and
  had no part in authoring L497, L47, L48 or L498.
- Allowed and actually read: the extraction folder listed above;
  `wiki/verification.md` in full; `wiki/anatomy.md` section headings
  and the Evidence and Tiers sections (lines 206-322); `tools/__init__.py`,
  `tools/core/harness.py` in full, `tools/core/words.py` (lines 1-60 and
  80-175) and `tools/core/maps.py` (lines 95-125) for the definitions
  `class_word` and `t_step` used in one probe, and a grep of the
  function names in `tools/core/words.py`, `exactlog.py`, `maps.py`.
  Git commands used: `git rev-parse HEAD`, `git status`,
  `git cat-file -e c031baa02`, `git ls-tree` of the evidence folder,
  and `git show c031baa02:<path>` piped into equality tests whose only
  output was identical/differ (the paths named above). No other file in
  the worktree or in the main checkout was opened; no tree search was
  run.
- Exposure to disclose. (1) `statement.md` in the extraction contained,
  beyond the statement field and the Conventions and Scope paragraphs,
  the card's Standing and Roadmap sections. Those describe, in prose,
  the excluded prior checker's approach (own breakpoint comparator,
  wrap-aware arc membership, collapse-optimized column-sum DP,
  certificate constants recomputed, floors checked against DP counts
  to k <= 600/700) and say it has no report or grade. (2)
  `evidence/_index.md` describes `verify/` in a seven-line paragraph
  with the same content, not a bare link line. I read both. Neither
  contains mathematics beyond the claim page, and no route named there
  was used here: my blocks come from visiting indices with no
  comparator-based evaluation rule and no arc-membership test, my
  column sums from a dominance count over absolute ones-count (no
  collapse DP), my counts from the raw survival table (no word, no
  excess). The grader decides whether this exposure matters.
- No messages were received or sent during the review; no work was
  delegated; no reconciliation or verification content reached this
  context before the verdict.
- The frozen subject stayed unchanged (commit resolves; worktree HEAD
  equals it; files identical as recorded above).

## (a) Restatement

Fix m in {3, 5}, b = +1 (and, the statement says, equivalently b = -1
because nothing below depends on b). A word v_1..v_k in {0,1}^k with
prefix ones-counts a_i survives through level k when m^{a_i} > 2^i for
every i <= k. N_m(k) is the number of surviving words of length k; the
statement asserts in passing that this equals the number of residue
classes mod 2^k whose parity word never dips, by L47 (iii). Put
theta' = log_m 2 (irrational, in (0,1)), f(j) = floor(j theta'),
s_j = f(j) - f(j-1) for j >= 1 (a 0/1 word with s_1 = 0), and
P(d) = {d theta'} on the circle [0,1). Fix a window length L (L >= 1 is
implicit, since floor((k-1)/L) appears).

(i) For every j >= 1 the window (s_{j+1}, ..., s_{j+L}) is a function
of the point P(j): its i-th letter is 1 iff P(j+i-1) >= P(-1). The L+1
points P(0), P(-1), ..., P(-L) cut the circle into L+1 cells; P(j) is
never one of these points, so it lies inside one cell. Each cell has a
block (the window value on that cell), and the set of these L+1 blocks
contains every window that occurs in the word.

(ii) For any block w and any starting excess e >= 0, colsum_e(w), the
number of length-L choice sequences that never take the excess below
zero, is nondecreasing in e, and equals 2^L exactly when e >= |w| (|w|
the number of ones in w).

(iii) With B(m, L) the minimum of colsum_0 over the L+1 blocks,
N_m(k) >= B(m, L)^{floor((k-1)/L)} for every k >= 1 and every L. The
two integer inequalities B(3,512) 10^512 > 19^512 and
B(5,256) 50^256 > 99^256 hold, and yield N3(k) >= (19/10)^{k-512} and
N5(k) >= (99/50)^{k-256} for all k >= 1, hence
liminf N3(k)^{1/k} >= B(3,512)^{1/512} > 19/10.

(iv) With L498's upper bound, (19/10)^{k-512} <= N3(k) <= r3^k for all
k >= 1, r3 = R^{1/65}, R = 65^65/(24^24 41^41), r3 < 1932/1000. L497
owns only the lower bound; no claim that lim N3(k)^{1/k} exists.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": PASS. The coverage in (i) is
  for every j >= 1 by an exact partition; the only excluded points are
  the L+1 breakpoints, and P(j) = P(-i) would need (j+i) theta' to be an
  integer with j+i >= 1, impossible since 2^{j+i} is never a power of
  an odd m. Re-derived; also checked exactly for j <= 6000 at both
  certificate lengths.
- Induction that presupposes termination: not applicable. The only
  induction is the finite chain N_m(1+nL) >= B^n on n.
- Probabilistic or averaging heuristics presented as proofs: PASS.
  None used. The proof's closing remark on Sturmian frequencies is
  labeled as unexploited slack, not used.
- Circular use of a statement equivalent to the claim: PASS. The lower
  bound uses L47's transfer structure and its own partition; L498 is
  consumed only for the upper half of (iv), and L498's statement
  asserts no lower bound.
- Exceptional sets dropped from density arguments: PASS. No density
  argument; the measure-zero breakpoint set is handled exactly.
- Finite verification cited as more than base-case coverage: PASS. The
  containment sweep (j <= 10000) and the brute-force anchor (k <= 14)
  are labeled consistency data and anchoring in the docstring, index
  and card; the all-k quantifier is carried by the partition proof and
  the chaining, which I re-derived. The certificate inequality is a
  finite integer fact that legitimately propagates to all k through
  (iii).
- Convergence of a relaxed or averaged system standing in for the
  actual objects: not applicable.
- 2-adic conjugacy misuse (Collatz-specific): PASS / not applicable.
  The claim is about survivor words and residue classes and its Scope
  paragraph disclaims every statement about individual orbits.

Named patterns:

- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family asserted from finitely many
  instances: PASS. For fixed m the constants L and B are absolute with
  no dependence on k; (iii) is stated and proved for every L, and I
  checked it exactly for L = 1..24, k <= 400, and at L = 512 and 256
  for k <= 720.
- Extremal claims audited in the claim's own units: PASS. B is a
  minimum over exact integers; both threshold inequalities were
  recomputed as integers from my own B; the 191/100 and 199/100
  controls fail as claimed. The Scope paragraph's display "~1.907" is
  not in the claim's units and is off (finding 4).
- Consequence sentences are claim surfaces: attacked separately.
  "hence liminf ... > 19/10": holds (N3(k)^{1/k} >= B^{floor((k-1)/512)/k}
  -> B^{1/512}). "(iv) ... for all k >= 1": holds given L498. "Lower
  bound only on this row" and "No claim that lim exists": consistent
  with the proof. Scope: "display approximation ~1.907": refuted as a
  display (finding 4). Scope: L493's bound "is strictly stronger
  asymptotically": not checkable in my read set (limitation).
- Carry hypotheses actually used by a quantified argument: PASS. No
  boundedness or realizability hypothesis is needed; all vectors are
  finite nonnegative integer vectors.
- A composition inherits its unproved premises: the proof consumes
  L47 (ii) (transfer matrices and base vector), L47 (iii) (the class
  reading in the statement), and L498 (b),(c) in (iv), all at tier 0
  at `c031baa02`. I checked that the proof uses nothing beyond what
  those statements state. Reported under (e); not a mathematical
  defect.
- Reproducibility notes are claims: PASS. 29/29 in both modes; wall
  times 0.16 s and 6.4 s against "~0.10 s" and "~7.0 s"; "No floats
  appear anywhere in this folder" holds for `main.py` (no float
  literal, no true division, all comparisons integer); `verify/` not
  read.
- Verifier quotations are claims: the card's Standing paragraph
  characterizes a prior checker and says no report or grade is
  retained; the standing row reads tier 0, consistent with that. The
  characterization of the checker itself is outside my read set
  (limitation).
- Verdict words spelled in full: refutation-failed is written in full
  throughout this report.
- Certified-bracket functions fail loudly: PASS. `cmp_points` asserts
  `lhs != rhs`; `floor_theta` and `word_prefix` loop to exact powers
  with no caps; no bracket routine exists.
- A harness leg with no failing input is decoration: PASS. Fifteen
  mutants of the author's program (attack 4.3) trip every leg: A
  (count, distinctness, balance), B, C (cross-check, monotonicity,
  saturation, strictness), D, E (brute force, known prefix,
  nondecreasing, chaining instance), F1, F2. The one green mutant is an
  equivalent enumeration, explained below.
- A gate that reads caches instead of re-running is defective: PASS.
  `main.py` recomputes everything on each run; it reads no files. The
  hard-coded `N3_KNOWN_PREFIX` is an anchor constant, which I
  re-derived by brute force.

Neighboring disciplines: no statistical inference is made (correlated
samples not applicable). Coverage match: each leg's coverage is stated
in the docstring and index; quick mode certifies weaker constants
(9/5 at L = 64 and 97/50) and says so; only full mode certifies the
statement's constants.

## (c) Weakest steps, re-derived

1. **The left-endpoint block rule (proof of (i)).** Letter i of the
   window at circle point x is the indicator of {x + (i-1) theta'} >=
   P(-1), that is, the arc [P(-1), 1) pulled back by the rotation
   through (i-1) theta'. Its jumps are at x = P(-i) (arc start) and
   x = P(-(i-1)) (arc end at 0). Both indicators are right-continuous
   (the arc is closed at P(-1) and the value at 0 is 0 < P(-1)), so the
   value on the open cell to the right of P(-c) equals the value at
   P(-c) itself: letter i = [P(y) >= P(-1)] with y = i-1-c. For y = -1
   this is 1; for y = 0 it is [0 >= P(-1)] = 0; for other y equality is
   impossible, so it is [P(y) > P(-1)]. That is exactly the rule in the
   proof and in `interval_blocks`. Over i = 1..L the jump set is
   {P(0), ..., P(-L)}, so the window is constant on every open cell,
   and P(j), j >= 1, is never a breakpoint. Checked exactly: blocks
   rebuilt from occurring windows agree with the rule cell by cell, and
   adjacent cells differ in exactly letters c and c+1 at P(-c) (letter
   1 only at P(0), letter L only at P(-L)) with the predicted
   directions.

2. **Monotonicity, saturation, and the window inequality ((ii) and the
   first line of (iii)).** A path from e with choices v has excess
   e + a_t - W_t after t letters (W_t the prefix ones-count of w). The
   same choices from e+1 give excess one higher at every step, so
   survival is preserved and the map is injective:
   colsum_e <= colsum_{e+1}. Death at step t needs w_t = 1 and
   e + a_{t-1} - W_{t-1} = 0, so e <= W_{t-1} <= |w| - 1; for
   e >= |w| all 2^L paths survive. (Conversely, at e = |w| - 1 the
   all-zero choice dies at the last jump, so colsum_e < 2^L for
   e < |w|; the proof notes this is not needed.) Since g_{j+L} = W g_j
   with W the product of the window's matrices and all entries
   nonnegative, N_m(j+L) = sum_e colsum_e(w) g_j(e)
   >= colsum_0(w) N_m(j) >= B N_m(j). Checked exactly: the identity
   N_m(j+L) = sum_e colsum_e(w_j) g_j(e) for j <= 60 at both rigs with
   g_j from the raw survival table and colsum from the dominance
   count; N_m(j+L) >= B N_m(j) for every j <= 208 (m = 3) and j <= 464
   (m = 5).

3. **Exponent algebra and display conversion ((iii)).** N_m(1) = 1, so
   N_m(1+nL) >= B^n; N_m is nondecreasing since each level doubles the
   mass and sheds at most g(0) <= mass; with n = floor((k-1)/L),
   1+nL <= k, so N_m(k) >= B^n. Since B >= 1 (the all-ones choice
   survives from e = 0 on every block) and
   n >= (k-1)/L - (L-1)/L = (k-L)/L, N_m(k) >= (B^{1/L})^{k-L}. The
   integer inequality gives B^{1/L} > 19/10, hence
   (B^{1/L})^{k-L} >= (19/10)^{k-L} **for k >= L**. For k < L the
   exponent is negative and this last comparison reverses; the target
   still holds because N_m(k) >= 1 > (19/10)^{k-L}. The proof omits
   this one-line case (finding 1). The liminf display follows from
   N3(k) >= B^{floor((k-1)/512)}.

## (d) Strongest attack

The claim's whole all-k content rides on (i): if the block of any cell
were mis-evaluated, B would be the minimum over a set that omits a
window that actually occurs, and the certificate would be about the
wrong words. The most exposed cell is the last one in circle order,
[max breakpoint, 1), whose right end is 1 = P(0): it is the only place
where a wrap or endpoint special case could bite, and for both rigs it
is exactly the cell whose block attains B (argmin cell 512 of 512 at
m = 3, 256 of 256 at m = 5, each with multiplicity 1). I attacked the
rule three ways: (1) rebuilt every cell's block from an occurring
window at the cell's first visiting index j >= 1, with cells located by
bisection on exact rationals 2^d / m^{f(d)} and no evaluation rule at
all; all 513 and 257 blocks agree cell by cell with the author's, all
cells are visited (by j <= 1054 and j <= 339), and every P(j) is
strictly inside a cell; (2) verified the discontinuity bookkeeping
exactly (which letters flip between adjacent cells, and in which
direction); (3) mutated the rule in the author's program (drop the
y = -1 case; set both y = -1 and y = 0 to 1; reverse the comparison;
drop a breakpoint; break the negative-d floor), and each mutant trips
legs A, B or D. The attack failed: the rule is the right-limit value of
a right-continuous map, and the certificate is computed on the words
that occur.

The runner-up was the display conversion for k < L, which is reversed
as written; it produces no counterexample because N_m(k) >= 1 closes
it, and the displayed floors were verified exactly for every
k = 1..720 at both rigs.

## (e) Dependencies

Standing rows read (from `standing_rows.md`, `collatz/standing.md` at
`c031baa02`): L47 proved, tier 0; L48 proved, tier 0; L498 proved,
tier 0; L497 itself proved, tier 0. No `standing: stale` mark on any of
them. I could not read the live ledger (outside the read set); the
grader must re-read at filing.

Consumption, derived from the frozen bytes:

- **L47** — load-bearing. The proof takes the transfer structure
  g_{j+1} = M_{s_{j+1}} g_j with M_0 (g'(e) = g(e) + g(e-1)) and M_1
  (g'(e) = g(e+1) + g(e)) and the base g_1 = [1] from L47 (ii); the
  statement's parenthetical "equal, by the Terras bijection (L47 (iii)),
  to the number of never-dipped residue classes mod 2^k" rests on
  L47 (iii); L47 (i)'s word is re-derived in the proof's Lemma 0, and
  L47 (iv)'s monotonicity is re-derived in (iii). The proof uses
  nothing beyond L47's statement. I re-derived (ii) from the survival
  definition myself (the step e -> e + v - s is immediate) and checked
  the class reading for (m, b) in {(3, +-1), (5, +-1)}, k <= 12, with
  my own parity words and with `tools.class_word`; that does not lift
  L47's tier.
- **L48** — scope remark, classified as not load-bearing beyond
  L47 (iii). Every object in L497's statement (survival condition,
  N_m, theta', f, s, P, blocks, colsum, B) is defined without b; the
  only b-dependent object is the residue-class reading, and L47 (iii)
  already states that count is the same for every odd b. L48 is the
  cited home of b-blindness; if the grader counts it as a citation it
  reads tier 0 today.
- **L498** — load-bearing for clause (iv) only. (iv) restates
  L498 (b),(c): N3(k) <= r3^k for all k >= 1 with r3 = R^{1/65},
  R = 65^65/(24^24 41^41), r3 < 1932/1000; R, r3 and the bound agree
  verbatim with L498's statement field. I recomputed by integers that
  R < 2^65, 19319/10000 < r3 < 1932/1000, and 19/10 < 19319/10000 (the
  two-sided window is nonempty); that does not lift L498's tier.

Readings:

- **Current reading (ledger at c031baa02):** L47 and L498 are
  load-bearing citations at tier 0, so part (e) **fails** under the
  contract ("a tier-0 load-bearing citation fails the audit"). L48 is
  the same if counted.
- **Prospective reading (after the acceptances of L47, L48 and L498
  are in force at tier >= 1 with no stale mark):** part (e) **passes**;
  no other consumed row exists. The assignment's order (L47, L48 if
  required, L498 before L497) is the acyclic order this requires.

Rows mentioned but not consumed: L493 (Scope comparison), L441 and
L188 (Roadmap route suggestions), L115 (assignment context only). None
enters the proof.

## Attacks run

Numbering follows the assignment's four groups; each names its route
and outcome.

**1. Load-bearing steps.**

- 1.1 Lemma 0 (nu(j) = f(j) + 1; s_{j+1} = 1 iff P(j) >= P(-1)):
  re-derived; also holds at j = 0 (nu(0) = 1). Outcome: holds.
- 1.2 Letter-map discontinuities exactly at P(-i), P(-(i-1)); the L+1
  breakpoints are exactly the union; window constant on open cells:
  re-derived (c.1); exact adjacent-cell flip check at L = 512, 256,
  64, 5 for both m. Outcome: holds.
- 1.3 Wrap cell: P(0) = 0 is itself a breakpoint, so the last cell
  [b_L, 1) has right end P(0) and no cell wraps; its block (the argmin
  for both rigs) was rebuilt from an occurring window. Outcome: holds.
- 1.4 Interiority (no P(j), j >= 1, is a breakpoint): parity argument
  re-derived; exact check j <= 6000 at both certificate lengths.
  Outcome: holds.
- 1.5 Left-endpoint evaluation rule including y = -1 and y = 0
  special cases: right-continuity argument (c.1); cell-by-cell
  agreement with visiting-index blocks; mutants. Outcome: holds.
- 1.6 Superset claim "windows occurring anywhere in the word":
  windows at j >= 1 are covered by the proof; the j = 0 window
  (s_1..s_L) sits at the breakpoint P(0), outside the proof's
  interiority argument, yet equals the block of cell 0 by
  right-continuity; checked at every tested (m, L). Outcome: statement
  true; proof text has a one-sentence gap (finding 2).
- 1.7 Shift injection and saturation (ii), including the "exactly"
  reading (strictness below |w|): re-derived (c.2); exact on all 64
  words of length 6 and on all blocks at L <= 14 for every e <= |w|+1,
  by dominance DP, brute force and explicit matrix products.
  Outcome: holds.
- 1.8 N_m nondecreasing: re-derived; exact to k = 720 at both m.
  Outcome: holds.
- 1.9 Chaining from g_1 = [1] and the transfer identity
  N(j+L) = sum_e colsum_e(w_j) g_j(e): exact for j <= 60 both rigs;
  N(j+L) >= B N(j) for every admissible j <= 720 - L. Outcome: holds.
- 1.10 Exponent algebra floor((k-1)/L) >= (k-L)/L, B >= 1, and the
  display conversion: re-derived (c.3); the conversion reverses for
  k < L (finding 1); the displayed floors verified exactly for
  k = 1..720 at both rigs, and N_m(k) >= B^{floor((k-1)/L)} verified
  exactly for L = 1..24, k <= 400, and at L = 512/256 to k = 720.
  Outcome: statement holds; proof text gap.
- 1.11 "hence liminf > 19/10": re-derived. Outcome: holds.
- 1.12 (iv) as a faithful restatement of L498 (b),(c): compared
  clause by clause; integer arithmetic for r3's interval. Outcome:
  faithful.

**2. Premises at their recorded standing.** See (e). The proof uses no
more than each premise states. Outcome: the mathematics stands; (e)
fails under the current ledger reading.

**3. Edge cases and conventions.**

- 3.1 s_1 = 0 by the statement's f(1) - f(0) and by nu(1) - nu(0); L47
  defines s only from index 2; agreement for indices >= 2 via
  nu = f + 1. Outcome: consistent; the evidence's word generator
  disagrees at index 1 only (finding 3, unused index).
- 3.2 ">=" versus ">" in (i): equal on occurring points by parity.
  Outcome: holds. (A mutant replacing the rule by `cmp >= 0` stays
  green because `cmp == 0` iff y = -1: an equivalent rule.)
- 3.3 L = 1 and L = 2: blocks (0), (1) and the three length-2 blocks
  match occurring factors; B = 1 at L = 1. Outcome: holds; L >= 1 is
  implicit in floor((k-1)/L).
- 3.4 k <= L vacuity: for k < L the floors are < 1 <= N_m(k).
  Outcome: holds (see finding 1).
- 3.5 b = -1 remark: no object depends on b; class reading checked
  for b = -1 at k <= 12 by my own parity words. Outcome: holds given
  L47 (iii).
- 3.6 Sturmian balance of blocks (ones-count in {f(L), f(L)+1}) and
  blocks = distinct length-L factors of a long prefix at L <= 64 (a
  density datum, not claimed). Outcome: holds.
- 3.7 Scope display "near 2^(477/512) (~1.907)": exact bracket
  1.905251 < B(3,512)^{1/512} < 1.905252 and 2^476 <= B < 2^477.
  Outcome: display off (finding 4).
- 3.8 Runtime and check-count notes: measured. Outcome: holds.

**4. Evidence program.**

- 4.1 What it checks: legs A-F per rig as its docstring says; block
  rule identical to the proof's; column sums by excess-indexed forward
  DP and truncated backward covector (I verified the truncation
  argument: paths from e <= |w| never exceed excess L); sweep j = 1..J
  over word[j:j+L] = (s_{j+1}..s_{j+L}); counts by the excess
  recursion, anchored to brute force k <= 14 and a hard-coded prefix
  (both re-derived independently); thresholds and controls as integer
  inequalities. The sort of breakpoints affects only block order, not
  the block set, so a sort defect could not change any leg's outcome;
  the comparator matters only inside the letter rule, where mutants
  catch it.
- 4.2 Could it pass while the claim is false? The certificate legs are
  exact and the block set is the proof's; a false claim would need the
  proof's (i) to be wrong, and legs A + B together would catch a wrong
  block on any visited cell (all cells are visited by j <= 1054 and
  339). The uncovered case is the k < L conversion gap, which no leg
  tests and which is closed by N >= 1. Outcome: no path to a false
  pass found.
- 4.3 Planted controls (copies only): drop_y_minus_1 (5 fails),
  both_special_cases (6), reversed_letter (7), drop_breakpoint (6),
  floor_negative (8), no_death_forward (8), no_death_backward (4),
  backward_swapped (5), backward_unreversed (2), planted_dip in the
  covector (2, monotonicity), threshold_up (1, D), bad_prefix (1),
  recursion_off_by_one (3), oversubtract (7, incl. nondecreasing and
  chaining), sweep_word_inverted (6). Green by design:
  right_endpoint_rule (evaluates every breakpoint from the left; its
  block list is the author's rotated by one, same set, so legs are
  unaffected — an equivalent enumeration, not a dead leg), the
  `>=` rule (equivalent), and the brute-force `>=` probe (m^a = 2^i
  never occurs). Outcome: every leg has a failing input.

**Reproduction leg (structurally different from the author's routes).**
Author: blocks by left-endpoint rule with a sign comparator clearing
negative exponents; column sums by excess-indexed forward DP and
backward covector; counts by the word-driven excess recursion.
Reviewer: blocks by the window at each cell's first visiting index,
cells located by bisection on exact rationals 2^d / m^{f(d)} (a rule
that never evaluates at a breakpoint cannot share an endpoint
special-case bug, and Fraction ordering cannot share a comparator sign
bug); column sums by a dominance count over absolute ones-count
straight from the survival definition, cross-validated by explicit
matrix products and brute force at small L (a truncation or
death-handling bug in an excess DP has no counterpart in the dominance
count); counts by the raw table c[i][a] from m^a > 2^i with no word
and no excess (a word off-by-one cannot reach it). Results:
B(3,512) equals the author's value (144 digits, bit length 477);
B(5,256) equals the author's value (77 digits, bit length 254);
B(3,512) 10^512 > 19^512, B(5,256) 50^256 > 99^256; the 191/100 and
199/100 controls fail; N3(k) >= (19/10)^{k-512} and
N5(k) >= (99/50)^{k-256} exactly for k = 1..720; blocks = occurring
windows cell by cell.

## Findings

1. **Low; not load-bearing.** Proof of (iii), display conversion: the
   sentence "the certified integer inequalities ... convert this to
   N3(k) >= (19/10)^(k-512)" is valid only for k >= L. For k < L the
   comparison (B^{1/L})^{k-L} >= (19/10)^{k-L} is reversed (verified
   at k = L-1 for both rigs); the displayed floor still holds there
   because N_m(k) >= 1 > (19/10)^{k-L}. The statement is true for all
   k >= 1 (checked exactly to k = 720); the proof text omits the
   one-line case split.
2. **Low; not load-bearing.** (i)'s "windows occurring anywhere in the
   word": the proof's interiority argument covers windows at j >= 1
   (starting at s_2). The word's first factor (s_1..s_L), j = 0, sits
   at the breakpoint P(0) and is not covered by that argument; it is
   nevertheless the block of cell 0 by the right-continuity that also
   justifies the left-endpoint rule (checked at every tested (m, L)).
   The chaining uses j >= 1 only, and the evidence sweep starts at
   j = 1. Either read "occurring" as j >= 1 or add one sentence.
3. **Low; evidence-internal; not load-bearing.** `word_prefix` in
   `evidence/main.py` returns first letter 1 (its accumulator starts
   at nu(0) = 0, whereas the definition gives nu(0) = 1), while the
   statement's s_1 = f(1) - f(0) = 0; its docstring "s_1 .. s_length
   from the definition" is inaccurate at index 1. No leg consumes
   `word[0]` (verified by substituting the statement's value; all
   outputs unchanged). Letters 2 onward agree.
4. **Low; card body (Scope), not the statement; not load-bearing.**
   "B(3, 512)^(1/512) sitting near 2^(477/512) (display approximation
   ~1.907 ...)": exactly 1.905251 < B(3,512)^{1/512} < 1.905252 and
   2^476 <= B(3,512) < 2^477, so the root is below 2^(477/512)
   (~1.9074) and nearer 2^(476/512) (~1.9049); the display should read
   ~1.905. The certified 19/10 and the failing 191/100 control are
   unaffected (1.9 < 1.90525 < 1.91).
5. **Dependency standing; load-bearing for the tier, not for the
   mathematics.** L47 (ii),(iii) and L498 (b),(c) are consumed
   outright and read tier 0 at `c031baa02`; L48 is a scope remark
   whose content is covered by L47 (iii) and the b-free definitions.
   Part (e) fails under the current reading and passes once their
   acceptances are in force (see (e)).

No finding refutes the frozen statement or breaks a load-bearing step
of the proof.

## Verdict

**refutation-failed.** Clauses (i)-(iv) survived every attack above;
the four textual findings are repairable in place without changing the
statement. The (e) qualification stands as recorded: under the ledger
at `c031baa02` this report does not by itself warrant tier 1 because
L47 and L498 read tier 0; under the prospective reading it does.

## Limitations

- The live ledger was outside my read set; dependency standing is
  read from `standing_rows.md` at `c031baa02` only.
- `evidence/verify/` was excluded; I cannot check the card's Standing
  description of the prior checker, nor the Conventions sentence "No
  floats appear anywhere in this folder" beyond `main.py`.
- L493's statement is not in the extraction; the Scope sentence that
  L493's bound is strictly stronger asymptotically was not checked.
- The class reading (L47 (iii)) was checked independently only for
  k <= 12; beyond that it rests on L47.
- My independent code lives in the scratch `work/` folder, not under
  `evidence/verify/`; the durable-evidence rule requires the integrator
  to preserve it (with the rerun line above) for it to count as a leg.
  `indep_blocks.py` takes about six minutes because it recomputes
  powers per comparison; the other scripts run in under a minute.
- The statement-field comparison against card lines 14-44 was done by
  whitespace-normalized equality after dropping the 13-character YAML
  key that opens line 14, with status-only output; I did not view the
  card file.
- Runtime measurements are from one machine (Python 3.13.12).

## Independence facts

Fresh context; role and model only (fresh-context session, Claude
Fable 5.1); read only the extraction folder, `wiki/verification.md`,
`wiki/anatomy.md` (headings, Evidence, Tiers) and the named parts of
`tools/`; no messages received or sent; no delegation; no tree search;
no card, research, review or grade opened; excluded `verify/` not
opened; exposure to the card's Standing/Roadmap prose and the
`evidence/_index.md` verify paragraph disclosed above; frozen subject
resolves and is unchanged; nothing under the worktree or the
repository was edited, created or deleted.
