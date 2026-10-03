---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/report
title: L115 — refutation-charge whole-claim review, cycle 3
desc: |
  Third refutation-charge whole-claim review of L115 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): nine attacks, eight runnable
  exact-arithmetic legs (the block family from the two-sided mechanical
  word, all sixteen cells by dense matrix products, the (iii) existence
  clause instantiated at J1, eight planted controls); verdict
  refutation-failed, seven findings none a counterexample or an unsupported
  load-bearing step, part (e) under both the frozen and the pending standing.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# L115 — refutation-charge whole-claim review, cycle 3

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; no authorship or collaboration on L115 or its premises; no
  messages received or sent during the review; no delegation; read only the
  frozen extraction, the shared package `tools/` and the two law pages named
  below.
- **Frozen subject:** the paths named below as of 2026-09-18T04:19:12Z.
  A read-only worktree held the repository as it stood at exactly that
  state (verified with `git rev-parse HEAD`).
- **Extraction folder read (the only claim material read):** a frozen
  extraction folder in scratch, not filed, containing `statement.md`,
  `_proof.md`, `evidence/_index.md`, `evidence/main.py`,
  `evidence/util/fragments.py`, `premises/L47_statement.md`,
  `premises/L497_statement.md`, `premises/L498_statement.md`,
  `standing_rows.md`.
- **Repository-relative paths the extraction names (all under
  `collatz/theory/models_computation/L115_bounded_excess_fragments/`):**
  `_index.md` statement field (assignment: lines 15–98) and Conventions
  paragraph (lines 147–166); `_proof.md` (201 lines); `evidence/_index.md`;
  `evidence/main.py` (369 lines); `evidence/util/fragments.py` (285 lines).
  Premise statement fields: `theory/models_computation/L47_survival_sturmian_cocycle/_index.md`,
  `theory/models_computation/L497_m3_survival_growth_floor/_index.md`,
  `theory/models_computation/L498_m3_survival_upper_bound/_index.md`
  (statement fields only, as extracted). Standing rows: `collatz/standing.md`
  rows for L47, L115, L497, L498 as of 2026-09-18T04:19:12Z.
- **Byte identity of the extraction with the frozen paths:** verified by a
  silent `cmp` of each path as it stood on 2026-09-18T04:19:12Z against the
  extraction copy for `evidence/main.py`, `evidence/util/fragments.py`,
  `evidence/_index.md` and `_proof.md` — all four identical. The statement
  field and Conventions paragraph were not compared (the assignment forbids
  opening the card file; see Limitations).
- **Law pages read:** `wiki/verification.md` (whole) and `wiki/anatomy.md`
  section "Tiers" in the worktree of the repository as it stood on
  2026-09-18T04:19:12Z. Shared package read: `tools/__init__.py`,
  `tools/core/harness.py` (`Checker`, `evidence_parser`), which is all the
  evidence imports from `tools`.
- **Not read:** the L115 card body outside the statement field and the
  Conventions paragraph (but see the disclosure in Independence: the
  extraction file `statement.md` itself carried the card's Standing, Roadmap
  and Research sections); any other card; any research page or door;
  `evidence/verify/` (both retained records); any review, grade or verdict
  prose; the live ledger `collatz/lemmas.md`; no tree search was run.
- **Claim scope and convention:** the full statement field (parts (i)–(v)) as
  repaired as of 2026-09-18T04:19:12Z, with its Conventions paragraph (excess
  ceiling E distinct from the carry bound C; ledger-base convention g_1 = [1]
  with the level-1 death carried as the 1/2 term and Shed_E(1) = 0; certified
  set {2, 4, 5, 6}; c = (10/19)^512, u = 19/20, vhat = 483/500, J1 = 18409,
  E0 = 12; E-fragment truncation drops the E → E+1 flow at non-jumps and the
  down-child of e = 0 at jumps). Map: shortcut T; b-blind objects.
- **Independent reasoning and code:** re-derivations are written out in
  sections (c) and Attacks below. Code (reviewer's own, exact integer
  arithmetic) is retained beside this report under
  `collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/`:
  `indep.py` (reviewer's constructions), `a1_blocks.py`, `a2_colsums_matrix.py`
  (writes `a2_colsums.json`), `a3_dp_anchor.py`, `a4_semantic.py`,
  `a5_crossing.py`, `a5b_deep_ledger.py`, `a6_actual_word.py`, and
  `planted/` (the eight mutations of the evidence as unified diffs against
  the frozen evidence, with their outputs). Rerun, from that folder:
  `python3 a1_blocks.py && python3 a3_dp_anchor.py &&
  python3 a5_crossing.py && python3 a2_colsums_matrix.py && python3
  a4_semantic.py && python3 a6_actual_word.py && python3 a5b_deep_ledger.py`
  (a2 before a6; a5b takes about 6 minutes; the rest under a minute each;
  needs Python 3 with numpy). Planted controls: reconstruct each mutated
  copy from the frozen evidence and its `planted/<name>.patch` as the
  record's index page states, then `PYTHONPATH=<repository root> python3
  main.py` and `--quick`. This code was written in scratch and is retained
  here with the record.
- **Author evidence rerun (verbatim, `tools/` from the worktree on the
  path):** `python3 main.py --quick` → `ALL CHECKS PASS (20 checks)`, exit 0,
  0.21 s wall; `python3 main.py` → `ALL CHECKS PASS (37 checks)`, exit 0,
  2.28 s wall. Both match the card's "0.2 s" and "3.2 s measured niced under
  concurrent load" and `evidence/_index.md`'s "Quick ~0.2 s, full ~3 s".

## Independence

- Separation from authorship: this session had no part in writing L115, its
  proof, its evidence, or L47/L497/L498; it was given only the assignment and
  the extraction.
- Allowed material actually read: exactly the extraction folder listed
  above, `tools/__init__.py`, `tools/core/harness.py`, `wiki/verification.md`
  and the Tiers section of `wiki/anatomy.md`. No other file in the worktree
  or the main checkout was opened. No search of the tree was run (the only
  `grep` calls were inside `tools/` to locate `Checker` and
  `evidence_parser`, and inside `wiki/anatomy.md` to locate the Tiers
  heading).
- Frozen subject unchanged: the commit resolves; the evidence programs, the
  evidence index and `_proof.md` in the extraction are byte-identical to the
  committed files as of 2026-09-18T04:19:12Z (silent `cmp`, above).
- **Isolation-boundary disclosure (extraction defect, not a reviewer
  action):** the extraction file `statement.md` was described as "the claim's
  statement field ... and its conventions paragraph", but after those it also
  carried the card body's **Standing**, **Roadmap** and **Research** sections.
  I read the whole file in one pass before this was apparent. Those sections
  recount the two earlier reviews and their grades, name the cycle-1 witness
  (m = 3, L = 512, E = 2, num/den = 3, k = 1), describe an unfiled
  verification pass and its L = 1024 probe, and state the author's view of
  the (e) standing. The assignment had already listed the prior cycles'
  attack routes (the permitted exception), including "boundary probe of
  num/den > 1 (the successful attack)", so the incremental exposure is the
  exact witness, the grade words, and the L = 1024 probe. I did not use any
  of it: no attack below relies on the L = 1024 probe or on any verdict
  prose, and every finding is derived from the statement, proof, evidence
  and premises. The grader must weigh this exposure; a fresh reviewer would
  need a corrected extraction.
- No messages were exchanged during the review; nothing was delegated. The
  planted controls run mutated copies in scratch only; nothing under the
  worktree or the main checkout was created, edited or deleted.
- **Assignment/subject discrepancy disclosed:** the assignment says a
  "pre-freeze surface pass lands first" (the "exact superset" → "superset"
  phrase in (ii), and a full-mode evidence leg testing both (ii) conclusions
  at every certified cell to a stated k plus a card sentence that `--quick`
  does not recompute the window certificates). None of this is in the frozen
  bytes as of 2026-09-18T04:19:12Z: clause (ii) still reads "an exact
  superset" (as does L497(i) at the same pin, so the two are consistent),
  and `main.py` has no leg comparing the (ii) conclusions with S_E(k). I
  reviewed the bytes as frozen (Finding 1 records the coverage consequence).

## (a) Restatement

Fix m ∈ {3, 5}; parity words w_1..w_k are read LSB-first from the shortcut
map T (n → n/2 for even n, (mn + b)/2 for odd n); nothing below depends on
b. ν(j) is the least a with m^a > 2^j; level j is a jump iff ν(j) = ν(j−1)+1
(driving word s_j, defined for j ≥ 2); the excess of a word after j letters
is e_j = (#ones among w_1..w_j) − ν(j); N_m(k) counts length-k words whose
excess never goes negative. For a ceiling E ≥ 0, the E-fragment truncation
runs the survival recursion on vectors indexed by excess 0..E from g_1 =
[1]: at a non-jump, g'(e) = g(e) + g(e−1), and the mass that would move from
E to E+1 is discarded (Esc_E(j)); at a jump, g'(e) = g(e) + g(e+1), and the
mass that would move from 0 to −1 is discarded (Shed_E(j)); S_E(k) is the
total mass at level k.

(i) S_E(k) is the number of length-k words with 0 ≤ e_i ≤ E for all i ≤ k,
and — by the local Terras bijection (L47(iii)), one residue class mod 2^k per
word — the number of residue classes mod 2^k with that excess history.
S_E(j) = 2 S_E(j−1) − Shed_E(j) − Esc_E(j) exactly, with Shed = 0 at
non-jumps and Esc = 0 at jumps (a j ≥ 2 identity, the base being g_1);
S_E(k) is nondecreasing in k and in E; S_E(k) ≤ N_m(k), with equality
whenever E ≥ k − ν(k).

(ii) For any window length L, let B be the L+1 interval blocks of L497(i) (a
superset — in fact exactly the set — of the length-L windows of the driving
word), W_E(w) the product of the truncated step matrices along a block w, and
mincol_E / maxcol_E the least / greatest column sum of W_E(w) over all blocks
w and all E+1 columns. Then for every k ≥ 1 and rational num/den > 1: if
mincol_E·den^L > num^L then S_E(k) ≥ (num/den)^(k−L); and if 1 < num/den ≤ 2
and maxcol_E·den^L < num^L then S_E(k) ≤ (2den/num)^L (num/den)^k. Sixteen
certified cells are recorded as passing certificates taken from the
evidence's threshold ladder: eleven at m = 3, L = 512 (E = 2, 4, 5, 6, 7, 8,
12, 16, 24, 32, 48) and five at m = 5, L = 256 (E = 2, 4, 8, 16, 32), with the
listed lower and upper rationals; the m = 5, E = 32 upper (2/1) is vacuous.

(iii) (m = 3 only; conditional on two inputs) Inputs: L497 gives N_3(k) ≥
(19/10)^(k−512) for all k; L498 gives N_3(k)^65 ≤ R^k with R < (1932/1000)^65,
hence N_3(k)/2^k ≤ vhat^k, vhat = 483/500. With c = (10/19)^512, u = 19/20,
the predicate P(J): c·u^J ≥ 2·vhat^(2J) (integer form 19^J 10^512 500^(2J) ≥
2·20^J 19^512 483^(2J)) is monotone in J and holds exactly for J ≥ J1 =
18409. For every J ≥ J1 some jump level j ∈ (J, 2J] has g_(j−1)(0)/2^j ≥
(c/2)u^J/J, where g_(j−1)(0) is the excess-0 entry of the untruncated
cocycle's vector at level j−1; and for each E ∈ {2, 4, 5, 6} (whose upper
certificate num/den is < 19/10) the share Shed_E(j)/g_(j−1)(0) at that j is
≤ (2den/num)^512 (19/10)^512 J (10num/(19den))^J → 0 exponentially in J. So
along an infinite subsequence of jump levels each certified fragment covers
a vanishing share of first-dips. Uniformity in E fails for this mechanism:
at E0 = 12 the lower certificate gives S_12(k) ≥ (19/10)^(k−512) for all k,
so no upper certificate at any L can place S_12 strictly below rate 19/10,
and the mechanism cannot extend the certified set to E ≥ 12 against the
constant 19/10. Uniform-in-E anti-coverage is OPEN. No anti-coverage is
asserted for E ∈ {7,…,11} (see Finding 2 on the literal wording) or for
m = 5.

(iv) The balanced ray w_1 = 1, w_j = s_j (j ≥ 2) has excess exactly 0 at
every level, never dips, lies in every E-fragment, and is realized at each
level k by exactly one residue class mod 2^k in each rig (m, b) ∈ {3, 5} ×
{+1, −1}; so "every class in the fragment dips" is false at E = 0. The
all-ones word has excess j − ν(j) → ∞ (from 3^12 > 2^19, resp. 5^7 > 2^16),
exits every fragment, and never dips.

(v) b enters no defining object; every statement holds verbatim for b = −1;
the evidence re-verifies from raw orbits at k ≤ 14 for (3, ±1) and k ≤ 12
for (5, ±1). All parts are coefficient-layer facts about the survival DP,
not convergence mechanisms.

Conventions restated: E is the excess ceiling, not the carry bound C of
L114/L128 (no identification claimed); the level-1 death (word "0") is the
separate 1/2 term, so Shed_E(1) = 0, the word reading of Shed_E(j) being
exact for j ≥ 2; the anti-coverage argument uses only jump levels j > J1.

## Attacks run (each named, with route and outcome)

The assignment required attacks structurally disjoint from cycle 1
(2026-09-18T00:26:09Z, 14 attacks) and cycle 2 (2026-09-18T02:48:12Z, 17
attacks). Disjointness is argued per attack.

**A1 — Independent derivation of the block family without enumerating word
factors.** Route: the L+1 windows (t_c, …, t_{c+L−1}), c = −L..0, of the
*two-sided* lower mechanical word t_d = ⌊(d+1)θ⌋ − ⌊dθ⌋, θ = log_m 2,
computed from exact floor values (⌊dθ⌋ for d > 0 is the greatest f with
m^f ≤ 2^d; for d < 0 it is −⌊|d|θ⌋ − 1). Derivation: the letter i of the
window read at circle point x is 1 iff {x + (i−1)θ} ≥ 1 − θ iff x ∈
[P(−i), P(−i+1)); so letters are constant on the cells cut by P(0), …, P(−L),
and the point P(c) is the left endpoint of one cell and, with the ⌊·⌋ (≥)
convention, reads that cell's word. No sorting of breakpoints, no pairwise
circle comparisons, no scan of the one-sided word — unlike cycle 1 (factor
scan), cycle 2 (distinct factors of a 120,000/50,000-level prefix) and the
evidence (`interval_blocks`, sorted breakpoints with exact comparisons).
Outcome: 513 (resp. 257) distinct blocks, equal as a *set* to the evidence's
`interval_blocks(m, L)` for both rigs (order differs); ones-counts {323, 324}
and {110, 111}. Sanity (a scan, used only as a check and not as the
derivation): every actual window (s_{j+1}..s_{j+L}) for j ≤ 300,000 lies in
the family and every block is hit — the superset is exact, as the statement
says. **Survived.**

**A2 — The sixteen certificate cells by explicit (E+1)×(E+1) matrix
products over the A1 family, with ladder extremality.** Route: W ← M_{w_i} W
for i = 1..L on a dense integer object matrix (numpy object dtype), then
1^T W; the step matrices are written from the statement's move table
(non-jump: M[e][e] = M[e][e−1] = 1; jump: M[e][e] = M[e][e+1] = 1). Neither
the evidence's backward covector pass nor cycle 1's forward unit vectors nor
cycle 2's packed forward propagation. Outcome (`a2_colsums_matrix.out`,
`a2_colsums.json`): for all sixteen cells the recorded lower and upper
rationals pass as single integer inequalities mincol·den^L > num^L,
maxcol·den^L < num^L; and each recorded pair is exactly the ladder's extreme
passing member (largest passing lower, smallest passing upper) of the frozen
`THRESHOLDS` tuple, whose seventeen entries I verified to be strictly
descending (so "the evidence's threshold ladder" is well defined from that
tuple alone). Specific neighbours: mincol_12·10^512 > 19^512 holds while
mincol_8·10^512 > 19^512 fails; maxcol_6·128^512 < 243^512 holds while
maxcol_7·10^512 < 19^512 fails; for m = 5, E = 32: maxcol < 2^256 but
maxcol·256^256 ≥ 511^256, so 2/1 passes and 511/256 fails — "vacuous: too
short to separate from 2" is exact. Recomputed from my column sums: the
certified set (upper < 19/10) is {2, 4, 5, 6} and the first lower reaching
19/10 is E0 = 12. mincol and maxcol are both nondecreasing in E over the
m = 3 cells. **Survived.**

**A3 — Reviewer's own DP anchored two ways.** (a) My truncation versus my own
brute-force enumeration of all parity words at k ≤ 16, E ≤ 10, both m (the
evidence's brute force stops at k ≤ 12, E ≤ 8): S, Shed (j ≥ 2), Esc, N all
agree; the word reading gives Shed_E(1) = 1 while the DP's convention gives
0, exactly as the Conventions paragraph says. (b) My tables versus the
evidence's `truncated_levels`/`full_levels` at k ≤ 400 on the ladder E ∈
{0..8, 12, 16, 24, 32, 48}: identical; the ledger identity, Shed = 0 at
non-jumps / Esc = 0 at jumps, monotonicity in k and in E, and the gate as an
*iff* (S_E(k) = N_m(k) ⟺ E ≥ k − ν(k)) hold at every row; the death ledger
1/2 + Σ_jumps g_(j−1)(0)/2^j + N(k)/2^k = 1 holds exactly at k = 400. (c)
Level-1 convention against the (i) ledger: applying the identity at j = 1 with
S(0) = 1 requires Shed(1) = 1 (word reading) and would read 2 = S(1) under
the convention, so the identity is a j ≥ 2 statement, which is how the
statement can only be read (S_E(0) is undefined there). **Survived.**

**A4 — Class-level semantics from actual orbits at horizons beyond k = 14,
all four rigs, b = −1 included.** Route: vectorized over all 2^k residues at
once (numpy int64, overflow bound checked), walking T for k steps and
tracking a_j, e_j and its running min/max; censuses at *every* level j ≤ k
(the mod-2^k census gives each class mod 2^j exactly 2^(k−j) times, and the
divisibility is asserted). Horizons: k = 22 for (3, ±1), k = 20 for (5, ±1).
Checks: confined class counts for E ∈ {0..8, 12, 16} equal my S_E(j) at every
j; never-dipped classes equal N_m(j); the 2^k parity words are pairwise
distinct (`np.unique`) — one class per word, the bijection of (i)/(iv) at
these horizons; first-dip classes at level j confined through j−1 equal
Shed_E(j) for j ≥ 2 and, E-free, equal g_(j−1)(0) at jumps and 0 at
non-jumps — so the object named in (iii) is exactly the orbit-level count of
first dips; the balanced ray's word is realized by exactly one class, whose
replayed excess is identically 0; the b = +1 and b = −1 censuses are
identical entrywise. Cycle 1 used raw-orbit recounts and cycle 2 small-horizon
brute force; this leg is a different primitive (whole-census vectorization
with per-level divisibility) at deeper horizons and adds the first-dip census.
**Survived.**

**A5 — The crossing, the constants, the share algebra and the E0 = 12
incompatibility.** (a) The integer and rational forms of P(J) agree at
sampled J; the crossing found by an *upward scan* from a float estimate of
the zero of the log-ratio (18408.6): first true at J = 18409, with P(18408)
false and P(18410) true; 19·500² = 4,750,000 > 4,665,780 = 20·483²;
R = 65^65/(24^24·41^41) satisfies (19319/10000)^65 < R < (1932/1000)^65;
vhat = 483/500 = (1932/1000)/2; c·u^J = (19/10)^(J−512)/2^J. Cycle 1 used a
Fraction binary search and cycle 2 an alternative integer form; the scan and
the two-form comparison are different routes to the same endpoints. (b) Share
algebra re-derived (section (c)) and checked exactly as an identity at
j − 1 = J and a strict inequality for j − 1 > J for all four certified
cells; the base 10num/(19den) < 1 for each. (c) E0 = 12 as an *all-k*
incompatibility: for the tightest ladder rational below 19/10, 243/128, the
two bounds (19/10)^(k−512) ≤ S(k) ≤ (256/243)^512 (243/128)^k first
contradict at k = 431,883 (certified exactly by integers at k and k−1; the
float estimate is 431,882), so no upper certificate with rate < 19/10 can
coexist with the E = 12 lower certificate at any L. **Survived.**

**A5b — Numerical instantiation of (iii)'s existence clause at J = J1 =
18409 from the exact untruncated cocycle to level 2J1 = 36818 (m = 3).**
Route: my list-form recursion (116 s), N propagated by the ledger identity
and cross-checked against direct sums at stored levels. At J = J1: 11,615
jump levels in (J, 2J] (1 ≤ # ≤ J); the telescoped ledger N(J)/2^J −
N(2J)/2^(2J) = Σ_jumps g_(j−1)(0)/2^j holds *exactly* (common denominator
2^(2J)); the L497 floor holds at k = J and the L498 bound N(2J)^65 ≤ R^(2J)
and N(2J)/2^(2J) ≤ vhat^(2J) hold at k = 2J (instantiating the two inputs at
the levels the argument uses); the sum is ≥ (c/2)u^J; the maximum term
g_(j−1)(0)/2^j over the window is attained at the first jump j* = 18411 and
exceeds (c/2)u^J/J by about 10^273; for E ∈ {2, 4, 5, 6} the truncated DP to
j* gives S_E(j*−1) ≤ (2den/num)^512 (num/den)^(j*−1) and the actual shares
Shed_E(j*)/g_(j*−1)(0) ≈ 10^−805, 10^−312, 10^−221, 10^−164, each below its
stated bound (Finding 5 records that the bound itself is > 1 for E = 4, 5, 6
at this J). The same instantiation holds at J = 600, 2000, 5000, 9000,
12000, 15000, 18000 and 18408 (for J < J1 the conditional statement asserts
nothing; the instance holds anyway because the L497 floor is loose). The
floor N(k) ≥ (19/10)^(k−512) holds at every 512 ≤ k ≤ 36818. The L498 bound N(k)^65 ≤ R^k holds at every sampled k (step 97) up to 36818;
the leg's own summary line is `ALL OK`.
Cycle 1 telescoped at J = 30 and cycle 2 at small horizons; no prior cycle
instantiated the clause at J1. **Survived.**

**A6 — (ii) on the actual word by a transfer-matrix route, and both
conclusions to k = 6000.** For each of the sixteen cells: (1) for the first
200 (E ≤ 8) or 40 (E > 8) actual windows w_j = (s_{j+1}..s_{j+L}), the
explicit-matrix column sums satisfy S_E(j+L) = Σ_e colsum_e(W(w_j)) g_j(e)
exactly and lie in [mincol, maxcol]; (2) the bracket mincol·S_E(j) ≤
S_E(j+L) ≤ maxcol·S_E(j) holds for *every* j ≤ 6000 − L; the observed ratios
S_E(j+L)/S_E(j) sit at ≥ 1.9 × mincol and ≤ 0.92 × maxcol (the certificates
are far from tight on the actual word, as expected for a min/max over all
blocks and columns); (3) both conclusions S_E(k) ≥ (num/den)^(k−L) and
S_E(k) ≤ (2den/num)^L (num/den)^k hold as single integer inequalities at
every k ≤ 6000; (4) the proof's raw chaining bounds mincol^t ≤ S_E(k) ≤
maxcol^t 2^r (k − 1 = tL + r) hold at every k ≤ 6000. Cycle 2 checked the
conclusions to k = 4000; this leg tests the *intermediate* bracket and the
window identity, which cycle 2 did not, and goes to 6000. **Survived.**

**A7 — Planted controls on the author evidence (eight mutated copies under
`planted/`).**

- p1 recorded certificate E = 7 upper → 19/10: full **FAIL** (certificate
  re-derivation), quick pass (quick recomputes no certificates).
- p3 block boundary convention flipped (letter 0 at the breakpoint): full
  **FAIL** (certificates change; the 513-distinct check still passes because
  the mutated words are distinct non-factors).
- p4 J1 → 18408 (code line): **FAIL** in both modes.
- p5 ceiling bug at jumps for E ≥ 5 only (top state loses its kept mass,
  booked into Shed so the builder's mass-law and monotonicity asserts hold):
  quick catches it **only through m = 5** (whose excess reaches 6 by
  k = 12); every m = 3 quick check passes; full catches it at m = 3 by the
  k = 40 binding threshold and at m = 5 by the semantic recounts — see
  Finding 6.
- p7 ladder with 19/10 and 243/128 swapped: full **FAIL** on all four window
  checks, then a `ValueError` (empty `min`) — loud, nonzero exit.
- p2 jump/non-jump branches swapped in the covector pass, p6 forward instead
  of reversed letter order, p2b true transpose (matrix-vector pass giving row
  sums): **all pass**, both modes. This is not a blind spot: with P the
  index reversal e ↦ E−e, P M_0 P = M_1 and M_0^T = M_1, so column sums of
  W(complement w) are the reversed column sums of W(w), W(w)^T =
  W(reverse complement w), and B is closed under reversal; hence the
  multiset of column sums over B is invariant under each mutation and so are
  mincol and maxcol (verified numerically: minrow = mincol, maxrow = maxcol
  over B at m = 3, E = 6). Finding 7.
**Outcome:** every mutation that changes a mathematical value is caught in
full mode; the three that pass do not change any value.

**A8 — Statement edge cases and consequence sentences, read as claim
surfaces.** k = 1 in both (ii) implications (S_E(1) = 1 ≥ (num/den)^(1−L) and
1 ≤ (2den/num)^L(num/den)); num/den = 2 (upper conclusion 2^k, true);
num/den = 1 excluded by "> 1" (the ladder's (1,1) entry can never be a
certificate); (1,1)/(2,1) roles in the ladder; "E = 32 upper is vacuous"
(A2); "so no upper certificate at any L can place S_12 strictly below 19/10"
(A5(c)); "→ 0 exponentially" (A5(b), A5b); "an explicit infinite
subsequence" (one witnessed jump per J ≥ J1, j > J so infinitely many
distinct levels); "fragment coverage of survivors fails absolutely" (the
all-ones word: ν(j) ≤ (12/19)j + 1 from 3^12 > 2^19, resp. (7/16)j + 1 from
5^7 > 2^16, so the excess ≥ (7/19)j − 1, resp. (9/16)j − 1); "nothing is
asserted for E in {7,…,11}" — Finding 2; the certified set omits E = 3
(nothing false: the statement neither asserts nor denies E = 3, though it
follows by nesting from E = 4); the undefined symbol R — Finding 4.
**Survived** with two wording findings.

**A9 — Reproducibility notes and the unconditional class-level clause.** Both
modes rerun verbatim (Subject block); the (v) horizons k ≤ 14 / k ≤ 12 are
exactly what `check_semantic` runs; `evidence/_index.md`'s check list matches
the program's legs; the "instance-verified" label on the class-level reading
of (i) is honest (leg 6 verifies instances; the general statement is
L47(iii)'s). **Survived.**

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" → "all": **none.** (iii) is stated along a subsequence and
  says so; uniform-in-E is marked OPEN.
- induction presupposing termination: **none.** The inductions in (i) and
  (iv) are on the level index, well-founded.
- probabilistic or averaging heuristics presented as proofs: **none in the
  argument.** The pigeonhole is the exact max ≥ mean over at most J terms.
  The proof's m = 5 paragraph contains an unproved side remark (Finding 3);
  it supports a non-claim, not a conclusion.
- circular use: **none.** (iii) consumes L115's own (ii), which is proved
  independently of (iii).
- exceptional sets dropped from density arguments: **not applicable** (no
  density argument; every step is an exact identity or inequality).
- finite verification cited as more than base-case coverage: **none.** The
  sixteen cells are finite computations feeding all-k theorems whose proof
  is general; instance checks are labelled as such.
- convergence of a relaxed system standing in for the actual objects:
  **none.** The truncated system is the object of the claim; its relation to
  the full system is stated exactly (nesting, gate).

Named patterns:

- Model-class transport instead of entailment: **not applicable.**
- Uniformity over an infinite family from finitely many instances: **pass.**
  Constants depend on E through (num, den) and this is explicit; the
  uniform-in-E statement is declared OPEN with the witnessed obstruction.
- Extremal claims audited in the claim's own units: **pass.** Ladder
  extremality audited by computing mincol/maxcol exactly and testing the
  neighbouring rationals (A2); the E0 crossing audited as an all-k
  contradiction with its exact first k (A5(c)).
- Consequence sentences are claim surfaces: **pass with one wording finding**
  (Finding 2); each "so"/"hence" sentence attacked separately in A8.
- Carry hypotheses actually used: **pass.** The upper implication carries
  1 < num/den ≤ 2 in the statement and uses it in the proof; (iii) opens
  conditional on its two inputs and every use of L497(iii)/L498(b),(c) in
  the proof lies inside (iii): the "two rate inputs", the forced-mass step,
  the pigeonhole via (*), the share collapse via (*), and the crossing
  logic's comparison constant. The unused hypothesis j ≤ 2J in the share
  step is harmless.
- A composition inherits its unproved premises: **exposed correctly, tier
  pending.** L47(iii)/(iv), L497(i)/(iii), L498(b)/(c) are consumed; the
  statement names them, (iii) is marked conditional, `depends_on` lists all
  three. Their standing is the (e) item below.
- Reproducibility notes are claims: **pass** (A9).
- Verifier quotations are claims: **pass** for the one such sentence inside
  the statement field — "(recorded passing certificates from the evidence's
  threshold ladder)" — verified against the frozen `THRESHOLDS` by A2. The
  card body's Standing quotations are outside the subject.
- Verdict words spelled in full: **pass** in this report.
- Certified-bracket functions fail loudly: **not applicable** (no iteration
  caps); the harness's `next(..., None)` and `min()` fail loudly on
  mismatch (A7 p7).
- A harness leg with no failing input is decoration: **pass with one
  coverage note** (Finding 6): each leg has a failing input (A7); the
  quick-mode brute-force leg cannot see a ceiling bug at E ≥ 5 for m = 3.
- A gate that reads caches is defective: **pass.** `main.py` recomputes
  everything from claim-local builders; no cached summaries are read.
- Collatz-specific — 2-adic conjugacy misuse: **pass / not applicable.** Every
  class-level statement is about parity prefixes of residue classes mod 2^k
  at finite k; the statement says these are coefficient-layer facts, not
  convergence mechanisms; no true-for-the-shift step is transported to the
  integers.

The two neighbouring disciplines: no statistical inference occurs
(nothing to account for under correlated samples); each computational check
is matched to its coverage in the Attacks section.

## (c) Weakest steps, re-derived

1. **The upper chaining step of (ii).** With k − 1 = tL + r, 0 ≤ r < L:
   S_E(k) ≤ maxcol^t · S_E(1+r) ≤ maxcol^t · 2^r (doubling from S_E(1) = 1).
   If maxcol < (num/den)^L then S_E(k) ≤ (num/den)^(tL) 2^r =
   (num/den)^(k−1−r) 2^r. The target is (num/den)^(k−L) 2^L; the ratio
   target/bound = (num/den)^(1+r−L) 2^(L−r) = 2·(2den/num)^(L−1−r) ≥ 2 exactly
   when 2den/num ≥ 1, i.e. num/den ≤ 2. So the repaired hypothesis
   1 < num/den ≤ 2 is what the step needs and it is now carried; for
   num/den > 2 the step fails (the cycle-1 defect), and the statement no
   longer asserts anything there. The lower step needs only num/den > 1 and
   S_E(k) ≥ 1 (the balanced ray), giving (num/den)^(tL) ≥ (num/den)^(k−L).

2. **The share collapse in (iii).** At the witnessed jump j (j − 1 ≥ J):
   Shed_E(j) = g^E_(j−1)(0) ≤ S_E(j−1) ≤ (2den/num)^512 (num/den)^(j−1) by (ii)
   (needs 1 < num/den ≤ 2, true for 7/4, 28/15, 17/9, 243/128), and
   g_(j−1)(0) ≥ 2^j (c/2) u^J / J by (*). Dividing,
   (num/den)^(j−1)/2^j = (1/2)(num/(2den))^(j−1) ≤ (1/2)(num/(2den))^J
   because num/(2den) < 1 and j − 1 ≥ J, so the share is ≤
   (2den/num)^512 (num/(2den))^J J/(c u^J) = (2den/num)^512 (19/10)^512 J
   (20/19)^J (num/(2den))^J = (2den/num)^512 (19/10)^512 J (10num/(19den))^J,
   exactly the statement's bound; it tends to 0 iff 10num < 19den, i.e.
   num/den < 19/10, the defining property of the certified set. The proof's
   "j ≤ 2J" is not used. (Checked as an exact identity at j − 1 = J and a
   strict inequality beyond, A5(b).)

3. **The block superset and the bracket.** For the window after level j,
   letter i is 1 iff {P(j) + (i−1)θ} ≥ 1 − θ iff P(j) ∈ [P(−i), P(−i+1)), so
   the window is a function of the cell of P(j) among the L+1 cells cut by
   P(0), …, P(−L), and the L+1 cell words (read at the cells' left endpoints
   with the ≥ convention) form a superset of all windows; density of {P(j)}
   makes it exact. Then S_E(j+L) = 1^T W_E(w) g_j = Σ_e colsum_e g_j(e) with
   g_j ≥ 0, so mincol·S_E(j) ≤ S_E(j+L) ≤ maxcol·S_E(j), where the min/max are
   over the superset B (which only weakens both bounds in the safe
   direction). Verified on the actual word at every j ≤ 6000 − L (A6).

## (d) Strongest attack

The strongest attack was the combined recomputation of the sixteen
certified cells by a structurally new primitive (explicit dense matrix
products) over a block family derived by a new construction (two-sided
mechanical windows), with the ladder's neighbours tested for failure (A1,
A2), together with the full exact instantiation of (iii)'s existence clause
at J = J1 from the cocycle to level 36,818 (A5b). A wrong block, a
transposition or ordering error in the column-sum pass, an off-by-one at the
ceiling, a misplaced crossing, or an over-tight pigeonhole would each have
produced a mismatch. Nothing mismatched: every cell agrees with the recorded
rational and is exactly the extreme passing ladder member; the telescoping
identity holds exactly over 11,615 jumps; the pigeonhole bound is met with a
margin of about 10^273 at j* = 18411 and the actual shares fall below the
stated bounds. The attack failed because the mathematics is what the proof
says it is: the certificates are single integer inequalities on exactly
computed column sums, the chaining argument (as repaired) is a two-line
inequality, and the anti-coverage chain is an exact identity plus two
inequalities supplied by the cited premises.

The most productive attack on the *surfaces* was A8: it found one scope
sentence whose literal reading is contradicted by (ii) (Finding 2) and one
unproved remark in the proof's m = 5 paragraph (Finding 3). Neither is a
counterexample or an unsupported load-bearing step.

## Findings

1. **Severity: low. Load-bearing: no.** *Assignment/subject discrepancy and
   evidence coverage.* The "pre-freeze surface pass" the assignment describes
   is not in the frozen bytes: (ii) reads "an exact superset" (consistent with
   L497(i) at the pin; the phrase is also true — A1 shows the superset is
   exact), and `main.py` has no leg comparing either (ii) conclusion with
   S_E(k). Consequence: the author evidence could pass with a wrong chaining
   argument (as it did before the cycle-1 repair). My A6 supplies that check
   to k = 6000 for all sixteen cells. A full-mode leg testing both
   conclusions at every certified cell, and a card sentence that `--quick`
   recomputes no window certificates (A7 p1 shows quick passes with a wrong
   recorded certificate), remain worth landing; they do not affect the
   verdict.

2. **Severity: low. Load-bearing: no.** *Scope sentence literally false as
   written.* Clause (iii) ends "Nothing is asserted for E in {7,...,11}",
   while clause (ii) records certified rate cells at E = 7 (15/8, 39/20) and
   E = 8 (17/9, 39/20). In context the sentence means no *anti-coverage*
   assertion, and the following sentence ("No anti-coverage claim is made for
   m = 5") shows the intended form. Suggested wording: "No anti-coverage is
   asserted for E in {7,...,11}." Nothing mathematical changes.

3. **Severity: low. Load-bearing: no.** *Unproved remark in the proof's m = 5
   paragraph.* `_proof.md` says "The death series sums to 1 − lim N_5(k)/2^k,
   which is bounded away from 1 (the survival family keeps positive mass in
   the limit)". Existence of the limit is fine (N_5(k)/2^k is nonincreasing by
   the ledger), but positivity is proved nowhere in the frozen subject and is
   not supplied by any cited premise: L497(iii)'s floor (99/50)^(k−256) gives
   only N_5(k)/2^k ≥ const·(99/100)^k → 0. Numerically N_5(k)/2^k =
   0.176026… at k = 1000, 2000, 3000, and a positive-drift argument would
   prove positivity, but none is written. The sentence explains why *no*
   anti-coverage claim is made for m = 5, so no conclusion of the statement
   rests on it. Budget phrasing would be honest: "the inputs supply no lower
   bound on late death terms for m = 5, so no anti-coverage statement is
   claimed."

4. **Severity: informational. Load-bearing: no.** The symbol R in (iii)
   ("N_3(k)^65 <= R^k with R < (1932/1000)^65") is not defined inside L115's
   statement field; it is L498's constant 65^65/(24^24·41^41). The conclusion
   N_3(k)/2^k ≤ vhat^k uses only the two displayed properties, so any R with
   them serves; a parenthetical "(L498's constant)" would close the gap.

5. **Severity: informational. Load-bearing: no.** *Quantitative content of
   the share bound near J1.* At J = J1 the bound (2den/num)^512 (19/10)^512
   J (10num/(19den))^J is about 10^−481 for E = 2 but about 10^21, 10^113 and
   10^152 for E = 4, 5, 6 — vacuous there; for E = 6 it falls below 1 only for
   J ≳ 4.5 × 10^5. The statement's assertion is the limit ("→ 0
   exponentially"), which is correct, and the actual shares at j* = 18411 are
   about 10^−805, 10^−312, 10^−221, 10^−164. No defect; recorded so that no
   reader takes the bound as effective at J1.

6. **Severity: informational. Load-bearing: no.** *Quick-mode coverage of
   the ceiling for m = 3.* At k ≤ 12 the maximum excess is 4 (m = 3), so the
   quick brute-force cross-check never exercises the truncation at E ≥ 5 for
   m = 3, and the gate-iff check there is always the equality case. A
   planted ceiling bug for E ≥ 5 (A7 p5) passes every m = 3 quick check; it
   is caught in quick mode only by m = 5's legs and in full mode by the
   k = 40 binding threshold. Full mode is the certifying run and the card
   says so; noted as a harness-coverage fact.

7. **Severity: informational. Load-bearing: no.** *Robustness of the
   certificates to reversal/transposition.* The truncated products satisfy
   P M_0 P = M_1 (P the index reversal) and M_0^T = M_1, and the block family
   is closed under reversal; hence forward vs reversed letter order,
   jump/non-jump swap, and row sums vs column sums all yield the same mincol
   and maxcol over B (A7 p2, p2b, p6 pass; verified directly). This is why
   the harness correctly passes those mutations; it also means an ordering
   or transposition slip in any implementation cannot change a certificate.

No finding is a counterexample to any clause, and no load-bearing step is
unsupported within the frozen subject given its cited premises.

## (e) Dependencies

Premises consumed by the proof, the clauses used, and whether the proof uses
more than the premise states:

| Premise | Clauses consumed | Where | Uses more than stated? | Tier as of 2026-09-18T04:19:12Z (standing_rows.md) | Stale mark |
|---|---|---|---|---|---|
| L47 | (iii) local Terras bijection (all odd b); (iv) N(j+1) = 2N(j) − g_j(0) at jumps; (ii) the matrices M_0, M_1; (i) s Sturmian | (i) class-level reading, (iv) unique realizing class in all four rigs, (v); (iii) telescoping | No. L47 quantifies over all odd b and m ≥ 3 odd, covering (3, ±1), (5, ±1). | **0** | none |
| L497 | (i) the L+1 interval blocks as a superset of all windows, for m ∈ {3, 5}, any L; (iii) N_3(k) ≥ (19/10)^(k−512) for all k ≥ 1 | (ii) bracket over B (both m); (iii) rate input and the constant 19/10 | No. (i) is stated for both rigs and any L; (iii) is stated for all k ≥ 1. | **0** | none |
| L498 | (b) N_3(k)^65 ≤ R^k; (c) R < (1932/1000)^65, hence N_3(k)/2^k < (966/1000)^k | (iii) rate input | No. Both clauses are stated for every k ≥ 1; the proof uses ≤ where L498 gives <. | **0** | none |

Reading used: the frozen `standing_rows.md` as of 2026-09-18T04:19:12Z,
where L47, L497 and L498 all read `proved`, tier 0, no stale mark. I could
not read the live ledger (outside the read set).

- **Under the current standing (all three at tier 0):** part (e) **fails** —
  every one of the three is a load-bearing citation (L47(iii) for the
  class-level clause of (i) and the realization clause of (iv); L497(i) for
  every (ii) certificate; L497(iii) and L498(b),(c) for (iii)). The statement
  exposes the (iii) conditionality explicitly and lists all three in
  `depends_on`; the (i)/(iv) class-level clauses are not flagged conditional
  in the statement but name the bijection and its source. A tier-0
  load-bearing citation fails the audit under the contract.
- **Under the pending standing described in the assignment (acceptance
  records for L47, L497, L498 filed and the ledger regenerated so that all
  three read tier 1 with no stale mark):** part (e) **passes**. The grader
  applies whichever reading holds at integration; this report grants
  nothing prospectively.

The two inputs of (iii) are also instantiated as data at the levels the
argument uses (A5b): the floor at every 512 ≤ k ≤ 36818 and the L498 bound at
sampled k ≤ 36818 — consistent with the premises, not a verification of them.

## Verdict

**refutation-failed.**

No clause of the statement as repaired as of 2026-09-18T04:19:12Z was
refuted; no load-bearing step of `_proof.md` is unsupported given the cited
premises at their stated content; the sixteen certified cells, the crossing
J1 = 18409, the certified set {2, 4, 5, 6}, the crossing E0 = 12 and both
witnesses were reproduced by structurally different routes; the author
evidence reruns green in both modes and every planted mutation that changes a
value is caught in full mode. The findings are two wording repairs (Findings
2 and 4), one unproved but non-load-bearing remark in the proof (Finding 3),
one assignment/subject discrepancy with an evidence-coverage consequence
(Finding 1), and three informational notes. Part (e) fails under the frozen
standing (three tier-0 premises) and passes under the pending standing; the
grader identifies the applicable reading.

## Limitations

- The statement field and Conventions paragraph in the extraction were not
  byte-compared with the card as of 2026-09-18T04:19:12Z (the assignment
  forbids opening the card file); the four other subject files were and are
  identical. The extraction's `statement.md` also carried card-body sections
  the assignment excluded (disclosed under Independence).
- The live ledger at the commissioning revision was not read (outside the
  read set); dependency standing is reported from `standing_rows.md` as
  of 2026-09-18T04:19:12Z and, prospectively, from the assignment's
  description.
- L47, L497 and L498 were taken at their statement fields; their proofs and
  evidence were not examined (out of scope for this review and outside the
  read set). Part (iii) and the class-level clauses are only as good as those
  premises.
- Computational horizons: block family and all sixteen cells exact and
  complete; (ii) conclusions and bracket to k = 6000; semantic recounts to
  k = 22 (m = 3) and k = 20 (m = 5); the (iii) instantiation exact at J = J1
  and eight smaller J; the floor at every k ≤ 36818 and the L498 bound at
  sampled k. The infinite-k content of (ii) and (iii) rests on the proofs
  re-derived in (c), not on these horizons.
- My independent code is exact but lives in scratch; it becomes durable
  evidence only if the integrator files it under `evidence/verify/`.
- The extraction supplied no independent copy of L497(i)'s block definition
  beyond its statement text; my derivation of the family (A1) is from that
  text and the standard arc argument written out in (c)3.
- No check of the proof's m = 5 side remark beyond the numerical probe
  (Finding 3); it is not load-bearing.

## Independence facts (recap)

Fresh context; role and model only (fresh-context session, Claude Fable 5.1);
read only the extraction folder, `tools/` (`__init__.py`,
`core/harness.py`) and the law pages `wiki/verification.md` and the Tiers
section of `wiki/anatomy.md`, all in the read-only worktree of the repository
as it stood on 2026-09-18T04:19:12Z; no messages; no delegation; nothing
created, edited or deleted under the worktree or the main checkout; the
frozen commit resolves and the four compared subject files are byte-identical
to it; one isolation-boundary disclosure (excluded card-body sections present
inside the extraction's `statement.md`), not acted upon.
