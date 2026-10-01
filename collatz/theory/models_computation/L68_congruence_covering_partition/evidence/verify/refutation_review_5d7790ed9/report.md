---
name: theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/report
title: L68 refutation-charge whole-claim review (subject revision 5d7790ed9)
desc: |
  Refutation-charge whole-claim review of L68 at revision 5d7790ed9, the
  statement repaired after 4b32b39b7, by a fresh-context session: thirteen
  attacks with a runnable numpy leg of 88 checks and ten planted controls on
  the author evidence (six caught, four equivalent rewrites); verdict
  refutation-failed, every clause recomputed by a structurally different
  route; seven findings, none load-bearing, Findings 1 and 2 standing as
  reviewed.
tags: []
sources: []
created: 2026-09-19T03:00:00Z
updated: 2026-09-19T03:00:00Z
---

# L68 refutation-charge whole-claim review (subject revision 5d7790ed9)

***

Verdict: **refutation-failed**. Every clause of the frozen statement field
survived independent recomputation by structurally different routes, and the
proof's load-bearing steps re-derive. Findings 1 and 2 below are defects in
proof text and premise attribution that no statement clause consumes.

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Refutation charge:
  whole-claim review of L68's statement field, Conventions paragraph, proof
  and author evidence.
- Frozen subject: commit `5d7790ed9` (`5d7790ed97c5b01f43d33fa9afa53f561fc55331`,
  resolves in a read-only worktree at that revision, whose HEAD is that
  commit). Repository-relative paths, all under
  `collatz/theory/models_computation/L68_congruence_covering_partition/`:
  - `_index.md`: the front-matter `statement:` field and the body's
    `**Conventions.**` paragraph (the card has no Scope paragraph); nothing
    else on that page is in the subject.
  - `_proof.md` (whole file).
  - `evidence/_index.md` (with the standard extraction cut), `evidence/main.py`,
    `evidence/util/ndk.py`, `evidence/util/dfa.py` (whole files).
  - Premise L20: the `statement:` field of
    `collatz/theory/models_computation/L20_dk_exactly_regular/_index.md` and
    its row in `collatz/standing.md`.
  - Premise L21: the `statement:` field of
    `collatz/theory/models_computation/L21_fixed_level_obstruction/_index.md`
    and its row in `collatz/standing.md`.
- Read as the frozen extraction (a frozen extraction folder in scratch, not
  filed): `statement.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`,
  `evidence/util/ndk.py`, `evidence/util/dfa.py`, `premises/L20_statement.md`,
  `premises/L21_statement.md`, `standing_rows.md`. `depends_on` at this
  revision is `[L20, L21]`.
- Frozen bytes confirmed: `git show 5d7790ed9:<path>` in the read-only
  worktree is byte-identical to the extraction's `_proof.md`, `evidence/main.py`,
  `evidence/util/ndk.py` and `evidence/util/dfa.py`; `evidence/_index.md`
  differs only by the extraction cut (see Independence for the exposure this
  comparison caused).
- Also read, as the assignment allows: `wiki/verification.md` (whole),
  `wiki/anatomy.md` section "Tiers", and in `tools/`: `tools/__init__.py`,
  `tools/core/harness.py` (`Checker`, `evidence_parser`), `tools/core/maps.py`
  lines 1-140 (`t_step`).
- Not read: the L68 card `_index.md` itself, any other card, research pages,
  any `evidence/verify/` folder, any review or grade. No tree search.
- Claim scope and convention: shortcut map T_{m,b} on the three rigs
  (3, +1), (3, -1), (5, +1); fixed-length LSB-first residue words with
  leading zeros (all 2^k words in the domain); minimal complete DFA with dead
  sink; per fixed k, horizons k <= 22 for (3, +1) and k <= 12 for the other
  two rigs, layer-2 horizons k <= 18 (m = 3) and k <= 12 (m = 5); cross-k
  observations carry the finite-data label.
- Independent code and rerun instructions (filed in this record folder,
  `evidence/verify/refutation_review_5d7790ed9/`, in place of the reviewer's
  scratch work folder): `verify_L68.py`
  (`PYTHONDONTWRITEBYTECODE=1 python3 verify_L68.py`; needs numpy 2.x; imports
  the author's `util/ndk.py`, at review time from the extraction and as filed
  from the card's `evidence/` folder located from its own path, only for the
  author-comparison legs; exit 0,
  82 checks, about 80 s) and `planted_controls.py` in the same folder
  (`PYTHONDONTWRITEBYTECODE=1 python3 planted_controls.py`; at review time
  `PYTHONPATH` named a checkout for `tools`, as filed the repository root
  found from its own location). Transcripts: `verify_run.txt`,
  `planted_controls_run.txt`, `full_run.txt`; the ten planted controls are
  filed under `controls/` as unified diffs against the frozen evidence with
  the reviewer's recorded outcome of each.

## Author evidence rerun

- Quick: `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py --quick`
  -> exit 0, `ALL CHECKS PASS (42 checks)`, 0.19 s CPU.
- Full (drop `--quick`): exit 0, `ALL CHECKS PASS (43 checks)`, 0.68 s CPU,
  2.7 s wall (the wall time is dominated by importing `tools`, which pulls in
  `typer` and `plasma-wiki`). The evidence page's "~0.6 s" matches the CPU time.
- Quick mode runs below the statement's horizons (enumeration 12/10/10,
  layer 2 10/10/10, oracle k = 8, spot limit 2^10, member sweep 2^14); the
  statement's 48 / 1,755 / 1,767, the k <= 22 horizon, the k = 40 DP and the
  k <= 18 lo sweep are exercised only by the full run, which I ran.
- What the 43 checks cover: affine sibling instances against `t_step` orbits
  (reps <= 2^14, hence levels <= 13); N(k) against the hard-coded tables;
  staircase; the P2 identity on `expand`'s own output; hash-consed minimal
  sizes against the recorded sequence (m = 3) and Moore minimization plus path
  counts at k = 6; the per-residue definitional oracle at k = 10; the forward
  lattice DP against enumeration and N3(40); the b = +1 sweeps (all-class rho
  >= 0, per-first-dip-class lo with attainers, class count = sum g); the
  (3, -1) inventory 48 / per-level / first witness / 1,755 / 1,767 /
  no-never-dipped-entry / member-side sweep n < 2^16 / coverage; DC1 and DC2;
  two mutation legs.

## (a) Restatement

Fix odd m >= 3 and odd b, T(x) = x/2 (x even), (m x + b)/2 (x odd), on the
rigs (3, +1), (3, -1), (5, +1). For a residue class c mod 2^j the parities of
the first j T-steps are constant on the class (by T^j(c + t 2^j) = T^j(c) +
t m^{a_j}), so a_j (odd steps among the first j) is a class datum; the class
drift-dips at level j iff 2^j > m^{a_j}, first-dips at its least such j, and is
never-dipped through k if it has no such j <= k. ND_k and the first-dip
families are languages of exactly k letters (LSB-first digits of c, leading
zeros kept; all 2^k words are residues). Per rig and per k up to the horizon
(22 / 12 / 12), a machine check establishes: (P1) the 2^k residues are
partitioned by the first-dip families at levels j <= k and ND_k; (P2)
sum_{j<=k} g(j) 2^{k-j} + N(k) = 2^k exactly; (P3) within the horizon,
g(j) > 0 exactly at the levels j for which some a >= 0 has 2^{j-1} <= m^a <
2^j; (P4) N(k), g(j) agree with a lattice DP over (level, odd-step count),
which for m = 3 reaches k = 40 and returns the recorded N3(k) including
14,990 / 27,328 / 46,611 / 93,222 at k = 19..22 and N3(40) = 6,402,835,000,
and the minimal complete-DFA sizes of ND_k for m = 3 are 3, 4, 5, 7, 10, 11,
15, 24, 25, 39, 40, 74, 111, 112, 220, 322, 323, 582, 583, 1117, 1581, 1582
(k = 1..22). Layer 2: with T^j(n) = (m^{a_j} n + rho_j)/2^j on the class, for
b = +1 every rho_j >= 0, so at a drift-dip level the dipping members form the
ray n >= floor(rho_j/d) + 1 (d = 2^j - m^{a_j} > 0); for each first-dip class
at its first-dip level, lo(c) = max(0, ceil((floor(rho_j/d) + 1 - c)/2^j)) is
<= 1 with maximum exactly 1 (m = 3 through level 18, m = 5 through 12), and
the classes attaining 1 are exactly those whose representative c satisfies
T^j(c) = c. For (3, -1), at a pair (level j, class) with d < 0 and rho_j < 0
the positive members that dip at level j are exactly 1 <= n <= U =
ceil(rho_j/d) - 1, and every negative member dips; a piece entry is such a
pair with a class member in [1, U]; there are exactly 48 piece entries at
levels j <= 12, the first at level 3, class 2 mod 8, U = 9; 1,755 pairs at
j <= 12 have d < 0, rho_j < 0, U >= 1 and 1,767 have d < 0, rho_j < 0. Layer
1's numerics (g, N, staircase occupancy, minimal sizes) coincide for (3, +1)
and (3, -1) at every k <= 12, but the partitions differ as set systems from
k = 2 (residue 1 first-dips at 2 under (3, +1) and never dips through 12
under (3, -1); ND_2 = {'11'} vs {'10'}; the first-dip-level classifications
disagree on exactly 2 / 4 / 2048 residues at k = 2 / 3 / 12); the numeric
coincidence is a parity-word phenomenon (the drift condition reads only a_j
and parity words biject with classes), not a residue-level one.

## Attacks run (name, route, outcome)

1. **Affine identity and parity agreement (section 1), re-derived.** For any
   integer n and n' = n + t 2^j: by induction on i <= j, T^i(n') = T^i(n) +
   t 2^{j-i} m^{a_i}, because for i < j the offset t 2^{j-i} m^{a_i} is even
   so the parities agree, the even step halves the offset, and the odd step
   maps it to m times half of it; at i = j the offset is t m^{a_j}. Both
   branches are exact divisions (m n + b is even for odd n, m, b), so the
   argument holds on all of Z, including negative n and the (3, -1) rig.
   rho_j = 2^j T^j(c) - m^{a_j} c is then class-invariant, and composing with
   one step gives rho_{j+1} = m rho_j + b 2^j (odd) or rho_j (even). Since
   m^{a_j} is odd, T^j(c) and T^j(c + 2^j) have opposite parity, so the two
   children of a class mod 2^j carry different (j+1)-th parities: the map
   class -> parity word is injective at every level, hence a bijection
   between the 2^j classes and the 2^j words. Outcome: the identity and the
   bijection hold; the proof states the parity-agreement half explicitly and
   the injectivity half only implicitly ("even exactly when t is even"). See
   Finding 2. Machine side: my direct classification gives identical first-dip
   levels and a_k for the representatives c, c + 2^k and c - 2^k (negative) at
   every residue, all three rigs, k <= 16 (and the author's `expand` values
   T^k(c), a_k agree with direct orbits on every alive class to k = 22).
2. **P1 at the set level to k = 22 by a structurally different route.**
   Direct vectorised orbit simulation of every residue mod 2^k with the drift
   test applied at each level (no affine bookkeeping, no trie expansion); the
   author's `alive[k]` key set equals my never-dipped set at every k <= 22
   for (3, +1) and k <= 12 for the other rigs; g(j) agrees. The author's own
   set-level check stops at k = 10 (oracle) and its affine spot check reaches
   only representatives <= 2^14 (levels <= 13); beyond, P1's set content in
   the evidence rests on section 1 plus count-level DP agreement. Outcome:
   holds to the full horizon.
3. **P2 with g(j) and N(k) from separate arrays.** g(j) taken at modulus 2^j
   and N(k) at modulus 2^k satisfy the identity at every k; the level-j
   residue count at horizon k equals g(j) 2^{k-j}. Outcome: holds. Tautology
   probe: `expand(..., mutate_dip=True)` still satisfies the author's P2 leg
   at K = 8 and 12 (it is caught by the survivor-count leg, not by P2); see
   Finding 3.
4. **P3 staircase.** My own set {j <= K : some a has 2^{j-1} <= m^a < 2^j}
   equals the first-dip levels from route 2: {1, 2, 4, 5, 7, 8, 10, 12, 13,
   15, 16, 18, 20, 21} (m = 3, K = 22; also its k <= 12 prefix for (3, -1))
   and {1, 3, 5, 7, 10, 12} (m = 5). Boundary 2^{j-1} = m^a only at (a, j)
   = (0, 1) for m in {3, 5}, j <= 60; level 1 is a first-dip level (class 0
   mod 2, a_1 = 0). The unused constant `STAIRCASE` in `main.py` equals the
   output of the `staircase()` function the check uses. Outcome: holds.
5. **P4 counts by three routes.** (i) Direct classification (route 2) gives
   N3(1..22) = 1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734, 1295,
   2114, 4228, 7495, 14990, 27328, 46611, 93222 and N5(1..12) = 1, 2, 3, 6,
   10, 20, 35, 70, 140, 266, 532, 1008, equal to `N3_RECORDED`,
   `N5_RECORDED`. (ii) Backward memoised completion count over (j, a) (not
   the author's forward sweep): same values, N3(40) = 6,402,835,000, and the
   k = 40 identity. (iii) Exhaustive bit-mask enumeration of parity words to
   k = 24 agrees with (ii) at k = 23, 24 (168,807 and 286,581). The alive rule
   (2^i <= m^{a_i} for all i <= j) matches (S3); N[0] = 1, g[0] = 0 are the
   empty-word conventions. N3(40)/2^40 = 0.00582334, matching L21's truncated
   fraction. Outcome: holds.
6. **P4' minimal sizes by two routes of my own.** (i) Global Moore-style
   partition refinement over all trie states plus the dead sink, iterated to a
   fixed point with no depth-by-depth assumption; (ii) explicit residual
   (suffix-set) counting to k = 14. Both give the statement's 22-term
   sequence for (3, +1), its 12-term prefix for (3, -1), and agree with the
   author's hash-consing at every k. Conventions checked: k = 1 (ND_1 =
   {'1'}: 3 states) and k = 2 (ND_2 = {'11'}: 4 states) as the complete-DFA
   count with dead sink; the accepting depth-k class is the residual {epsilon};
   an alive prefix is never dead-equivalent because 2^j <= m^a implies 2^{j+1}
   <= 2 m^a < m^{a+1} (checked for j <= 40, m in {3, 5}). Outcome: holds.
7. **Q1 (rho >= 0 for b = +1).** rho_0 = 0 and rho_{j+1} in {rho_j, m rho_j
   + 2^j} keeps rho >= 0; machine: rho_j >= 0 for all 2^j classes at every
   j <= 18 (m = 3) and j <= 12 (m = 5), computed from direct orbits. The ray
   shape n >= floor(rho/d) + 1 follows from d > 0 alone; rho >= 0 adds that
   the threshold is >= 1 (no member <= 0 dips) and that no (d < 0, rho < 0)
   pair, hence no piece, exists for b = +1. Outcome: holds.
8. **Q2 (lo <= 1, max 1, attainers = fixed-point classes).** For every
   first-dip class at its first-dip level (all sum g(j) classes, j <= 18 for
   m = 3, j <= 12 for m = 5), exact lo from direct orbits: max 1; attainers
   exactly (1, 0), (2, 1) for m = 3 and (1, 0), (5, 1), (7, 13), (7, 17) for
   m = 5; each attainer's representative is a T^j fixed point; the identity
   c d - rho = 2^j (c - T^j(c)) gives lo >= 1 iff T^j(c) >= c (asserted on
   every class); the strict case T^j(c) > c never occurs in range, so the
   "exactly" holds in both directions. The 5x+1 cycles 1-3-8-4-2-1,
   17-43-108-54-27-68-34-17 and 13-33-83-208-104-52-26-13 verified; the
   proof's 80 mod 128 remark verified (lo = 2, rho_7 = 624, ray from 209,
   208 a T^7 fixed point). 0 as representative of 0 mod 2 is inside the
   convention (all residues are words; T(0) = 0). Outcome: holds.
9. **Q3-Q6 ((3, -1) pieces) by two routes.** (i) Member-side, definition
   only: for every n in [1, 2^17) and j <= 12, n dips off-ray at j iff
   T^j(n) < n while 2^j < 3^{a_j}; the distinct (j, n mod 2^j) pairs number
   48, split 3:1, 4:1, 5:1, 6:3, 7:3, 8:3, 9:5, 10:5, 11:18, 12:8, the level-3
   entry unique and equal to (3, 2, U = 9). (ii) Class-side with rho from
   direct orbits of representatives: 1,767 pairs with d < 0, rho < 0; 1,755
   with U >= 1; 12 with U = 0 (exactly the pairs with d <= rho < 0); 48 with
   least positive member <= U, identical to (i) as a set. U = ceil(rho/d) - 1
   equals the code's `-(rn // (-d)) - 1` at every pair; positive n dips iff
   n d > rho iff n <= U; negative members dip (n d > 0 > rho; direct orbits
   on five negative members per entry). Every member in [1, U] of every entry
   dips and the first member above U does not. The largest positive member of
   any piece entry is 92, so the evidence's n < 2^16 member sweep is complete
   rather than truncated, and every off-ray dipping positive n at levels <= 12
   is ray-covered at some drift-dip level <= 12 (n < 2^17 swept; all members
   of all 48 entries checked). No entry lies in a class never-dipped through
   its level. Hand witness: 2 -> 1 -> 1 -> 1, a_3 = 2, rho_3 = 8 - 18 = -10,
   d = -1, U = 9; 10, 18, 26 do not fall below themselves in 3 steps.
   Outcome: holds.
10. **R1/R2/R3 (sign split).** T_{3,-1}(n) = -T_{3,+1}(-n) verified for |n| <=
    10^5 and proved in one line per branch; hence the parity word of c under
    (3, -1) is that of -c under (3, +1), and level_-(c) = level_+(-c mod 2^k)
    holds at every residue for k in {2, 3, 12, 16}. Disagreement counts 2 / 4
    / 2048 at k = 2 / 3 / 12 recomputed from direct classifications under both
    signs (32768 at k = 16, not claimed). ND_2 = {3} vs {1} ('11' vs '10');
    residue 1: level 2 under (3, +1), never dips through 12 under (3, -1). g,
    N and minimal sizes identical between the signs at k <= 12. Observation
    beyond the claim: the negation map is a letter-wise complement after the
    first 1, and every non-root alive prefix contains a 1 (class 0 mod 2 dips
    at level 1), so residuals correspond bijectively and the minimal sizes
    must agree at every k; numerically they agree to k = 22. The proof's
    "consistent with the bijection but not derived from it" is thus
    conservative, not wrong. Outcome: holds.
11. **Proof-text probes.** Section 4 bullet 3 tested on negative members:
    counterexample found (Finding 1). Section 2's aliveness extension checked
    (attack 6). The Conventions "Class language" sentence checked against
    (S3): a class drift-dips at level j iff its dipping members contain a ray
    (d > 0), and for d < 0 only finitely many positive members dip, so the
    sentence describes the drift notion consistently; ND_k's "nothing beyond
    level k" guard is correct.
12. **Evidence harness: legs, mutation legs, planted controls.** Each leg's
    failing input named (below); the two author mutation legs do what they
    say (a drift condition corrupted to 2^j > 2 m^{a_j} changes N(k) from
    k = 1 on and is caught by the recorded table; a deleted alive leaf at
    k = 10 is caught by the oracle). Ten planted controls on a copy of the
    evidence: a recorded value off by one (caught by the survivor-count leg),
    the dead sink dropped from `minimal_sizes` (caught by the size leg and the
    Moore cross-check), U off by one (caught by four (3, -1) legs), lo with
    floor instead of ceil (caught by both attainer legs), the rho recurrence
    sign flipped (caught by five layer-2 legs), the diff constant 2048 -> 2047
    (caught by DC2). Four plants pass because they are mathematically
    equivalent rewrites, not blind spots: `>` -> `>=` in `expand` and in the
    DP (2^j = m^a is impossible for j >= 1), `least = cc` without the c = 0
    substitution (class 0 never has d < 0), and representative 0 instead of
    2^k for c = 0 in `classify_residue` (T(0) = 0, a = 0, dips at level 1
    either way). Outcome: the harness detects every substantive corruption
    tried; no leg passes on a false claim.
13. **Dependency reading.** L20 and L21 rows read from `standing_rows.md`
    and confirmed against `git show 5d7790ed9:collatz/standing.md`: both
    `proved`, tier 1, no stale mark. What the proof consumes from each is
    assessed in (e).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present. Every "exactly" is an exact
  finite count that I recomputed.
- induction presupposing termination: not present; the only induction
  (section 1) is on the step index j.
- probabilistic or averaging heuristics as proofs: not present.
- circular use of a statement equivalent to the claim: not present. The DP
  agreement is checked against an independent enumeration; the bijection it
  relies on is proved from section 1 (attack 1).
- exceptional sets dropped from density arguments: not applicable (no
  density argument).
- finite verification cited as more than base-case coverage: not present.
  All per-k clauses carry explicit horizons; (P3) and the cross-k sentences
  carry the finite-data label; section 5 states nothing is quantified over
  unbounded k.
- relaxed or averaged system standing in for the actual objects: not
  present.

Named patterns:

- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: not
  present; horizons are stated on every clause, and the (Q2) bound is
  explicitly "finite machine data at the stated horizons, not a proved
  theorem in k".
- Extremal claims audited in the claim's own units: done; max lo computed
  exactly per first-dip class (attack 8); the exact counts 48 / 1,755 /
  1,767 / 12 and 2 / 4 / 2048 recounted (attacks 9, 10).
- Consequence sentences are claim surfaces: the statement's "so the members
  of a drift-dipped class that dip at its level form a full ray" and the
  R3 "numeric invariance is a parity-word phenomenon" sentence were attacked
  separately (attacks 7, 10) and hold. The proof's closing "Through k = 12
  the (3, -1) rays thus cover every dipping member" is proof text; it holds
  for positive members because every off-ray dipper at levels <= 12 is <= 92
  (attack 9).
- Carry hypotheses actually used: no hidden hypothesis; the only implicit
  step is the bijection (Finding 2), supplied by section 1.
- A composition inherits its unproved premises: L21 is cited for the
  bijection, which L21's statement does not assert as a theorem clause and
  whose scope there is (3, +1); the clause is proved inside the subject by
  section 1's argument (Finding 2, not load-bearing as a gap).
- Reproducibility notes are claims: rerun verbatim; 42 / 43 checks pass;
  runtime consistent with the page's figure in CPU time.
- Verifier quotations are claims: outside the reviewer's subject (the card's
  standing text was not read); for the grader.
- Verdict words spelled in full: refutation-failed, written in full here.
- Certified-bracket functions fail loudly: not applicable (exact integer
  arithmetic only; no caps or enclosures).
- A harness leg with no failing input is decoration: checked per leg. The
  two P2 identity legs pass on a corrupted drift condition (Finding 3); their
  only failing inputs are bookkeeping corruptions (a class dropped from or
  double-counted in `alive`/`g`, or a DP path lost). Every other leg has a
  named failing input, demonstrated by the planted controls.
- A gate that reads caches instead of re-running: not present; every
  quantity is recomputed on each run and compared with recorded targets.

Collatz-specific item: 2-adic conjugacy misuse (true-for-the-shift is not
true-for-the-integers): not present. Class-level clauses are stated about
residue classes; member-level clauses are derived from the integer affine
identity on Z; the Conventions paragraph explicitly warns that members of a
never-dipped class may still dip at horizons > k.

Neighbouring disciplines: no statistical inference (correlated samples not
applicable); each computational check's coverage matches its stated horizon
(the quick-mode shortfall is documented above and does not bear on the full
run).

## (c) Weakest steps, re-derived

1. **Section 1 (well-definedness and the parity-word bijection).** Re-derived
   in attack 1 for all integers and all odd (m, b): offset t 2^j becomes
   t 2^{j-i} m^{a_i} after i steps, even for i < j, so parities agree; at
   i = j the offset t m^{a_j} is odd for odd t, so the two children of a
   class carry different next parities and class -> parity word is injective
   at every level. The proof's sentence carries this ("even exactly when t is
   even") but only states the agreement direction. The lattice DP's warrant
   at k = 40, where no enumeration exists, rests on this bijection, and the
   proof attributes it to L21 (Finding 2).
2. **Section 4, first bullet (lo bound and attainers).** lo(c) >= 1 iff
   floor(rho/d) >= c iff rho >= c d iff 2^j (c - T^j(c)) = c d - rho <= 0 iff
   T^j(c) >= c; lo(c) <= 1 iff (c + 2^j) d > rho iff the member c + 2^j dips.
   So the clause "lo <= 1 with max exactly 1, attained exactly by fixed-point
   classes" is equivalent to: at every first-dip class the member c + 2^j
   dips, and T^j(c) > c never happens strictly. Both verified exhaustively
   at the horizons (attack 8). The equivalence to fixed points needs the
   strict case to be absent, which is finite data, not a theorem; the
   statement labels the horizons.
3. **Section 4, second bullet (U and the completeness of the inventory).**
   For d < 0, rho < 0 and n >= 1: n d > rho iff n |d| < |rho| iff n <
   |rho|/|d| iff n <= ceil(|rho|/|d|) - 1 = ceil(rho/d) - 1 = U. The class of
   0 has a_j = 0 and d = 2^j - 1 > 0, so every qualifying class has c >= 1
   and least positive member c < 2^j <= 2^12; the member-side sweep to 2^16
   therefore finds every entry. Verified by both routes (attack 9); the
   floor-division formula was checked pair by pair.

## (d) Strongest attack

The attack most likely to refute a statement sentence outright was the
direct probe of the (Q2) "attained exactly by fixed-point classes" clause: a
first-dip class with T^j(c) > c strictly at its first-dip level would give
lo = 1 without a fixed point (refuting "exactly") or lo >= 2 (refuting the
bound). I computed, for every first-dip class at levels j <= 18 (m = 3) and
j <= 12 (m = 5), the exact rho_j from direct orbits of the representative,
lo(c), and T^j(c) via the affine form, and asserted lo >= 1 iff T^j(c) >= c
class by class. No strict case exists in range; the attainers are exactly the
six listed fixed-point classes. It failed because for these rigs every
positive T-cycle element that is a first-dip representative at its cycle
length is exactly a fixed point (1 and 0 for m = 3; 1, 13, 17 and the
representative 0 for m = 5), and no other class has T^j(c) >= c at its
first-dip level within the horizons. The second-strongest attack, the
set-level reproduction of P1 to k = 22 by direct orbit classification
(attack 2), also failed to separate the author's sets from the definition.

## (e) Dependencies

- **L21** (`proved`, tier 1, no stale mark at 5d7790ed9). Consumed: the
  recorded anchors N3(20) = 27,328 and N3(40) = 6,402,835,000 that appear in
  L21's statement field (P4); both recomputed here by two routes. Cited for
  the parity-word/class bijection (statement R3 "(L21)", proof section 4 "the
  L21 bijection"); L21's statement uses "its parity word" as a definition but
  states no bijection clause, and its scope is (3, +1) while L68 applies the
  bijection to (3, -1) and (5, +1). The proof does not use more than L21
  states in any way that leaves a gap, because section 1 supplies the
  bijection for all odd (m, b) (attack 1); the attribution is inexact
  (Finding 2). L21's other clauses (Beatty first-dip levels, the ray
  threshold, the n = 1 obstruction) parallel L68's (P3), (Q1) and the (2, 1)
  attainer but are argued independently in L68 and not consumed. The other
  recorded values (N3(k) for k != 20, 40; all N5(k)) are constants in
  `main.py`, not in any premise; I recomputed all of them.
- **L20** (`proved`, tier 1, no stale mark). Declared in `depends_on` but
  not cited by the statement, the Conventions paragraph, the proof or the
  evidence; no step consumes it (its M_c in {0, 1} for even k <= 18 is the
  integer-side analogue of (Q2), folded at 2^k over all classes with a dip
  level, and L68 derives nothing from it). Not load-bearing; the declaration
  is an over-declaration, harmless under (e) since L20 stands at tier 1.
- **L67**: cited once in the Conventions paragraph as a contrast ("unlike the
  canonical integer encodings of L67"); undeclared; nothing derives from it;
  terminology only, not an (e) citation.
- No tier-0 load-bearing citation. Reading used: the frozen ledger rows at
  5d7790ed9 (`standing_rows.md`, confirmed by `git show`); I have no access
  to a later live ledger from this context (Limitations).

## Findings

1. **Proof section 4, bullet 3 is false for negative members** (severity:
   minor; not load-bearing). "If d < 0 and rho_j >= 0, no member dips at
   level j" fails on Z, which the proof's own section 1 ("any integer n") and
   bullet 2 ("for every negative n") adopt as the domain. Witness: (3, +1),
   class 3 mod 4 at level 2: a_2 = 2, d = 4 - 9 = -5, rho_2 = 4 * 8 - 9 * 3 =
   5 >= 0; the member n = -5 (= 3 mod 4) has T(-5) = -7, T^2(-5) = -10 < -5,
   and indeed n d = 25 > 5 = rho_2. The sentence is true for positive members
   (n > 0, d < 0 give n d < 0 <= rho). No statement clause consumes the
   bullet: (Q1) concerns drift-dipped classes (d > 0), and the b = +1
   "zero pieces" reading needs only rho >= 0 against the piece definition.
   Repair: "no positive member dips at level j".
2. **The parity-word/class bijection is attributed to L21 but not asserted by
   L21's statement, and is used beyond L21's scope** (severity: low; not
   load-bearing as a gap). The statement's "(L21)" and the proof's "the L21
   bijection" and the `lattice_dp` docstring rely on: distinct classes mod
   2^j have distinct parity words. L21's statement field only uses "its
   parity word" (each class has one) and is scoped to (3, +1); L68 applies the
   bijection to all three rigs, and the N3(40) clause depends on it (no
   enumeration exists at k = 40). The frozen subject does supply it: section
   1's "differ by t m^{a_j}, which is even exactly when t is even" gives, for
   odd t, opposite next parities for the two children of a class, hence
   injectivity by induction, and counting (2^j classes, 2^j words) finishes.
   Repair: state the injectivity sentence in section 1 and cite it instead of
   L21.
3. **The two P2 identity legs in the evidence cannot detect a wrong drift
   decision** (severity: low; evidence design; not load-bearing). Both
   `expand` and `lattice_dp` route every child or path into exactly one of
   g or the alive set, so sum g(j) 2^{k-j} + N(k) = 2^k holds by construction;
   with the drift condition corrupted to 2^j > 2 m^{a_j} the P2 leg still
   passes at K = 8 and K = 12 (the corruption is caught by the recorded-table
   leg). The legs do guard bookkeeping (a dropped or double-counted class
   fails them), so they are not pure decoration, and (P2) as a mathematical
   sentence is true (verified with g and N from separate arrays). Repair
   suggestion: say on the evidence page that P2's content is carried by the
   g/N cross-checks (recorded table, DP, oracle), not by the identity leg.
4. **Set-level certification of P1 in the evidence stops at k = 10**
   (severity: informational; no defect). The oracle runs at k = 10 and the
   affine spot check reaches representatives <= 2^14 (levels <= 13); at
   k = 11..22 the alive sets are warranted by the proven section-1 identity
   and count-level DP agreement. My direct route confirms the sets to
   k = 22, so the clause stands; the evidence page could state this
   coverage split.
5. **Undeclared third-party runtime dependency** (informational).
   `from tools import Checker, evidence_parser, t_step` executes
   `tools/__init__.py`, which imports `tools.cli` (`typer`) and `tools.core`
   (`plasma-wiki`); neither is named on the evidence page (both are in the
   root `pyproject.toml`). Not a mathematical defect; a bare `python3` without
   those packages cannot run the evidence.
6. **Observation, no defect: R1 is a theorem, not just finite data.** The
   conjugation T_{3,-1}(n) = -T_{3,+1}(-n) makes c -> -c mod 2^k carry the
   (3, -1) classification to the (3, +1) one, so g, N and staircase occupancy
   agree at every k, and because every non-root alive prefix contains a 1,
   the negation acts on residuals as a letter-wise complement and the minimal
   sizes agree at every k (verified numerically to k = 22). The statement's
   finite-data label at k <= 12 is conservative and correct as written.
7. **Over-declaration and unused constant** (informational). L20 is in
   `depends_on` but unused (see (e)); `STAIRCASE` in `main.py` is unused by
   the checks (the function `staircase()` is used) and agrees with it.

## Dependency standing read

From `standing_rows.md` at 5d7790ed9 (confirmed against
`git show 5d7790ed9:collatz/standing.md`):

- L20 `dk exactly regular`, models_computation, status proved, tier 1, no
  stale mark. Declared, not consumed.
- L21 `fixed level obstruction`, models_computation, status proved, tier 1,
  no stale mark. Consumed for N3(20) and N3(40); cited (inexactly) for the
  bijection.

## Verdict

**refutation-failed.** No clause of the frozen statement field or the
Conventions paragraph is false; every exact count, extremum, size, table
value and witness was reproduced by at least one route structurally
different from the author's, and the load-bearing steps of the proof
re-derive. Findings 1 and 2 are defects in proof text and premise attribution
that no statement clause consumes; they should be repaired but do not make
the proof fail for any clause (the false bullet is an unused case remark; the
bijection is proved by section 1's own argument). This is not "proof
defective; statement unresolved": every clause retains a complete argument
within the subject.

## Limitations

- I did not open the L68 card `_index.md`, the premise cards, or any
  `evidence/verify/` folder; the statement field, Conventions paragraph and
  premise statement fields are taken from the extraction as given. The
  extraction's `_proof.md` and evidence files were confirmed byte-identical
  to the frozen paths by `git show`; the statement and premise fields were
  not (that would have required opening cards).
- Dependency standing is read at the frozen revision; I cannot see a later
  live ledger from this context. If L20's or L21's standing changed after
  5d7790ed9, the grader applies the live reading.
- My independent code lived in a scratch work folder outside the repository
  at review time, as the assignment required, and was not then filed under
  `evidence/verify/`; it is filed in this record folder. It needs
  numpy (int64 headroom verified for every horizon) and, for the planted
  controls, a checkout supplying `tools`.
- Attacks are exhaustive within the stated horizons and at k <= 16 for the
  three-representative invariance check; nothing is asserted beyond the
  horizons except the labelled observations (sizes equal to k = 22 for
  (3, -1); diff count at k = 16), which are not part of the claim.
- The `wiki/anatomy.md` read was limited to the "Tiers" section as
  commissioned; the evidence contract section it references was not read.

## Independence

- Fresh context: this session received only the assignment text, the frozen
  extraction, the two law pages named, and the `tools/` files listed. No
  author plans, research pages, sibling verdicts, reviews or grades were
  read; no messages were exchanged; no delegation.
- The frozen subject stayed unchanged: commit 5d7790ed9 resolves in the
  read-only worktree (HEAD), and the extraction's `_proof.md`,
  `evidence/main.py`, `evidence/util/ndk.py`, `evidence/util/dfa.py` are
  byte-identical to the paths at that commit.
- Exposure to disclose: while confirming frozen bytes, after all attacks and
  computations were complete and before this report was written, three
  non-mathematical items outside the extraction reached my context: (i) the
  `diff` of `evidence/_index.md` printed the paragraph the extraction cut had
  removed, a pointer to `evidence/verify/` describing an earlier
  fresh-context harness "that confers no tier" and a graded refutation-charge
  review at subject revision 4b32b39b7 with "nine mutation probes and the
  grader's recount"; (ii) `git log -1` printed the commit subject "Repair
  L68's (3, -1) piece-inventory clause as the review's grade sketched";
  (iii) the `standing.md` grep also returned L68's own generated row (status
  proved, tier 0). None of these carries mathematical content, no attack
  direction or finding here derives from them (all attacks and their outcomes
  predate the exposure, as the transcripts `verify_run.txt` and
  `planted_controls_run.txt` show), and the refutation charge was applied in
  full. The grader rules on materiality.
- No other excluded communication or search exposure occurred; the worktree
  and the repository were not modified (all writes went to scratch).
