---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_2/report
title: L115 refutation-charge whole-claim review (repaired statement)
desc: |
  Second refutation-charge whole-claim review of L115 as of 2026-09-18
  (the repaired statement) by a fresh-context session (Claude Fable 5.1):
  seventeen attacks on the fragment ledger, the block family, the sixteen
  certificate cells, the repaired chaining step, the anti-coverage chain and
  the witnesses, with three runnable independent legs; verdict
  refutation-failed, six findings none a counterexample or an unsupported
  load-bearing step, contract part (e) reported unsatisfied.
tags: []
sources: []
created: 2026-09-18T03:45:00Z
updated: 2026-09-18T03:45:00Z
---

# L115 refutation-charge whole-claim review (repaired statement)

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Isolated assignment;
  not the author of L115, its proof, its evidence, or any premise; no prior
  context on this claim.
- **Frozen subject:** the paths named below as of 2026-09-18, read from a
  read-only worktree of the repository as it stood on that date; `git status`
  was clean before and after the review (nothing created, edited or deleted).
- **Claim:** L115 (bounded-excess fragments),
  `collatz/theory/models_computation/L115_bounded_excess_fragments/_index.md`,
  the whole `statement:` field (lines 15-94), parts (i)-(v), status `proved`,
  tier 0, `depends_on: [L497, L498]`.
- **Convention read:** the card's Conventions paragraph (lines 142-161): the
  excess ceiling E is a coefficient-layer parameter on abstract LSB-first
  parity words, not the carry bound C of L114/L128; the ledger base is
  g_1 = [1] (the word "1" at level 1), the level-1 death is the separate 1/2
  term of the death ledger, Shed_E(1) = 0 by convention, and the prose
  reading of Shed_E(j) is exact for j >= 2. The map is the shortcut T; b-blind
  cousin rigs (3, +-1), (5, +-1).
- **Proof:** `.../L115_bounded_excess_fragments/_proof.md` (whole file, 201 lines).
- **Author evidence:** `.../evidence/_index.md` (37 lines), `.../evidence/main.py`
  (369 lines), `.../evidence/util/fragments.py` (285 lines); shared harness
  `tools/core/harness.py` lines 20-112 (`Checker`, `evidence_parser`).
- **Premise statement fields:** `collatz/theory/models_computation/L497_m3_survival_growth_floor/_index.md`
  (`statement:` field only, lines 14-44, plus the `status`/`tier` lines),
  `.../L498_m3_survival_upper_bound/_index.md` (`statement:` field only, lines
  16-40, plus `status`/`tier`), `.../L47_survival_sturmian_cocycle/_index.md`
  (`statement:` field only, lines 15-46, plus `status`/`tier`; read because the
  proof cites its encoding bridge, see (e) and Finding 3).
- **Standing rows:** `collatz/standing.md` as of 2026-09-18, header (line 17)
  and the rows for L47, L115, L497, L498; `collatz/lemmas.md` rows for the
  same four ids (id and statement prefix only).
- **Law pages:** `wiki/verification.md` (whole page, 463 lines) and
  `wiki/anatomy.md` section "Tiers" (lines 280-321).
- **Not read:** anything under any claim's `evidence/verify/` (including L115's
  own `evidence/verify/refutation_review/`), research pages, roadmaps
  of other claims, other reviews or grades, the L497/L498/L47 pages beyond the
  fields named above, and no broad tree search was made. Exposure to L115's
  own Standing prose is disclosed under Independence.
- **Independent reasoning and code:** the mathematical re-derivations are in
  sections (c) and "Attacks" below. The runnable independent legs are
  reproduced in full in Appendix A-D of this report (legs A, B, C and the
  planted-control script). Rerun: save Appendix A as `indep_small.py`, B as
  `indep_windows.py`, C as `indep_bounds.py`; run `python3 indep_small.py`,
  `python3 indep_bounds.py` (Python 3.12 or 3.13, standard library only), and
  `L115_EVIDENCE=<path to the card's evidence/ folder> PYTHONDONTWRITEBYTECODE=1 python3 indep_windows.py`
  (leg B imports the evidence's `util.fragments` only for the cross-route
  comparison; the review's own computation does not depend on it). Each exits 0
  iff all its checks pass. Measured: A 37 s, B 23 s, C 167 s.

## Independence

- Separation from authorship: a fresh-context session given only the
  assignment text; no participation in constructing L115, its repair, its
  evidence or its premises.
- Allowed material actually read: exactly the paths in the subject block.
- Frozen subject unchanged: the worktree held the repository as it stood on
  2026-09-18; the paths above are what was read; the checkout stayed clean
  throughout.
- No messages were sent or received from any other agent or session; no
  delegation; no web access.
- **Exposure to disclose (grader to resolve).** The card `_index.md` was read
  as one file with `cat`, so its Standing paragraph (lines 181-258) and Roadmap
  (lines 259-296) entered context although the assignment excluded "the
  claim's Standing prose beyond the statement and its conventions". That prose
  restates the pre-repair witness the assignment itself already summarized
  (clause (ii), num/den = 3, k = 1), describes an unretained author-side
  verification pass (including a window probe at L = 1024), and states that
  part (iii) is conditional on its rate inputs. None of that content was used:
  no attack here runs L = 1024 or relies on any number or argument from that
  paragraph; every finding below rests on my own derivations and legs. The
  `evidence/_index.md` link line for `verify/` names the prior record's
  verdict in one sentence; the folder itself was not opened. `tools/core/harness.py`
  was read to confirm the exit protocol of the harness the evidence rides on.
- **Assignment defect to disclose.** The proof consumes L47(iii) (the Terras
  encoding bridge) for the class-level readings in parts (i) and (iv); L47 is
  neither in the assignment's premise list nor in the card's `depends_on`.
  Reported in (e) and Finding 3; I re-derived the bridge myself, so the
  mathematics does not hang on L47.

## (a) Restatement

Fix m in {3, 5} and the shortcut map T (n even -> n/2, n odd -> (mn + b)/2);
nothing below depends on b (part (v)). nu_m(j) is the least a with m^a > 2^j;
level j is a jump (s_j = 1) iff nu_m(j) = nu_m(j-1) + 1. For an LSB-first
parity word w_1..w_k with ones-count a_j, the excess is e_j = a_j - nu_m(j);
N_m(k) counts length-k words with e_i >= 0 for all i <= k. For E >= 0 the
E-fragment iteration acts on vectors indexed by 0..E from g_1 = [1] at excess
0: at a non-jump level g'(e) = g(e) + g(e-1), the flow E -> E+1 being dropped
(Esc_E(j)); at a jump level g'(e) = g(e) + g(e+1), the down-child of excess 0
being dropped (Shed_E(j)). S_E(k) is the total mass at level k.

(i) For every k, S_E(k) equals the number of parity words of length k with
0 <= e_i <= E for all i <= k, and (via the Terras bijection, one residue class
mod 2^k per word) the number of residue classes mod 2^k with that excess
history. For every level (j >= 2) S_E(j) = 2 S_E(j-1) - Shed_E(j) - Esc_E(j),
with Shed_E(j) = 0 at non-jump levels and Esc_E(j) = 0 at jump levels. S_E(k)
is nondecreasing in k and in E; S_E(k) <= N_m(k), with equality whenever
E >= k - nu_m(k).

(ii) Let L be a window length, B the L+1 interval blocks of L497(i) (asserted
to be a superset of every length-L window of s), W_E(w) the product of the
E-truncated step matrices along a block w, and mincol_E / maxcol_E the least /
greatest column sum of W_E(w) over all w in B and all columns e in 0..E. Then
for every k >= 1 and every rational num/den > 1: if mincol_E den^L > num^L then
S_E(k) >= (num/den)^(k-L); and if in addition num/den <= 2 and
maxcol_E den^L < num^L, then S_E(k) <= (2 den/num)^L (num/den)^k. The sixteen
listed cells (m = 3, L = 512, E in {2,4,5,6,7,8,12,16,24,32,48}; m = 5,
L = 256, E in {2,4,8,16,32}) each satisfy the two integer hypotheses with the
listed rationals, which are the extreme passing ones ("largest passing lower,
smallest passing upper"); the m = 5, E = 32 upper 2/1 is vacuous.

(iii) (m = 3 only.) With c = (10/19)^512, u = 19/20, vhat = 483/500, and the
inputs N_3(k) >= (19/10)^(k-512) (L497) and N_3(k)^65 <= R^k with
R < (1932/1000)^65 (L498), hence N_3(k)/2^k <= vhat^k: the predicate
P(J): c u^J >= 2 vhat^(2J) (integer form 19^J 10^512 500^(2J) >=
2 * 20^J 19^512 483^(2J)) is monotone in J and holds exactly for J >= 18409.
For every J >= 18409 some jump level j in (J, 2J] has g_(j-1)(0)/2^j >=
(c/2) u^J / J, where g is the untruncated cocycle's excess vector; and for
every E in {2, 4, 5, 6}, whose recorded upper certificate num/den is < 19/10,
Shed_E(j)/g_(j-1)(0) <= (2 den/num)^512 (19/10)^512 J (10 num/(19 den))^J at
that j, a bound tending to 0 exponentially in J. Uniformity failure: at
E0 = 12 the lower certificate gives S_12(k) >= (19/10)^(k-512), so no upper
certificate at any L can place S_12 (or any S_E, E >= 12) strictly below rate
19/10, and this mechanism cannot extend the certified set past 12 against the
current full-family constant. The uniform-in-E form is open; nothing is
asserted for E in 7..11; no anti-coverage claim for m = 5.

(iv) The balanced ray w_1 = 1, w_j = s_j (j >= 2) has excess exactly 0 at
every level, never dips, lies in every E-fragment, and is realized at each
level k by exactly one residue class mod 2^k in each rig (m, b), so "every
class in the fragment dips" fails already at E = 0. The all-ones word has
excess j - nu_m(j) -> infinity (from 3^12 > 2^19, 5^7 > 2^16), exits every
fragment and never dips.

(v) b enters no defining object; every statement holds verbatim for b = -1,
re-verified semantically from raw orbits at k <= 14 for (3, +-1) and k <= 12
for (5, +-1).

## Attacks run

Each attack is named with its outcome. "Held" means the attacked step
survived; a defect is filed under Findings.

1. **Move table and truncation exactness (proof (i)).** Re-derived: an odd
   step raises a_j by 1, nu rises exactly at jumps, so the excess move is
   -1 (jump, even), 0 (jump, odd), 0 (non-jump, even), +1 (non-jump, odd);
   dips occur only from excess 0 at a jump, escapes only from excess E at a
   non-jump; the two dropped flows are disjoint. Leg A rebuilt S/Shed/Esc by
   my own truncation and by direct enumeration of all 2^k words at k <= 14
   (m = 3) and k <= 12 (m = 5), E <= 10: equal at every entry (sheds and
   escapes from k >= 2), ledger exact, Shed = 0 at non-jumps, Esc = 0 at
   jumps. **Held.**
2. **Monotonicity and gate (statement (i)).** Re-derived: Shed + Esc <=
   S_E(j-1) because the dropped mass at a jump is g(0) and at a non-jump g(E),
   each a single entry; so S_E(j) >= S_E(j-1). Nesting in E from set
   inclusion. Gate: e_i <= i - nu(i), and i - nu(i) is nondecreasing since its
   increments are 1 - s_i in {0, 1}; so E >= k - nu(k) makes the ceiling
   inert. Strictness below the threshold is witnessed by the all-ones word.
   Leg A checked S_E(k) <= N_m(k) with equality iff E >= k - nu_m(k) at every
   (E, k) in range. **Held.**
3. **Terras bijection (class-level reading of (i) and (iv)).** Own proof: for
   odd m, b, write n = 2t + w_1 mod 2^k; if w_1 = 0 then T(n) = t, if w_1 = 1
   then T(n) = m t + (m + b)/2, an affine bijection of Z/2^(k-1) because m is
   odd; the remaining k-1 parities of n are the parities of T(n); induction on
   k gives exactly one class mod 2^k per length-k word. Leg A enumerated all
   residues mod 2^k in all four rigs, k <= 14 (m = 3) and k <= 12 (m = 5):
   the word map is a bijection, the word is a class invariant (r, r + 2^k,
   r - 2^k agree), the confined class counts equal S_E(k) for E <= 10, the
   b = +1 and b = -1 counts agree, and the balanced ray has exactly one
   realising class. **Held** mathematically; the disclosure gap is Finding 3.
4. **Block family and superset (ii, L497(i)).** Re-derived: s_(j+i) = 1 iff
   {(j+i-1) theta'} >= 1 - theta' = {-theta'}; so the window after level j is
   determined by which of the L+1 arcs cut by P(0), P(-1), ..., P(-L) contains
   P(j), and P(j) is never a breakpoint for j >= 1 (irrationality). Leg B
   built the driving word to 120 000 levels (m = 3) and 50 000 (m = 5) by an
   exact bit-length rule (m^nu < 2^j iff bit_length(m^nu) <= j), collected the
   distinct length-L factors, found exactly L+1 = 513 and 257, and found the
   factor set equal, as a set, to the evidence's circle-partition blocks.
   **Held.**
5. **Column sums and all sixteen certificate cells (ii).** Leg B computed all
   E+1 column sums of every block by packed forward propagation (all starts
   in one big integer, 600-bit slots), a different primitive from the
   evidence's backward row pass; agreement with the evidence's
   `colsums_over_block` was also checked on sample blocks. For every cell the
   recorded lower passes (mincol den^L > num^L), the recorded upper passes
   (maxcol den^L < num^L), and the ladder neighbors fail. Exact rates
   mincol^(1/L), maxcol^(1/L) (m = 3, L = 512): E=2 1.740391/1.747306,
   E=4 1.848093/1.859648, E=5 1.868101/1.881911, E=6 1.880239/1.896229,
   E=7 1.888028/1.906152, E=8 1.893232/1.913461, E=12 1.902376/1.930888,
   E=16 1.904695/1.941345, E=24 1.905246/1.956677, E=32 1.905252/1.968623,
   E=48 1.905252/1.985689; (m = 5, L = 256): E=2 1.773102/1.783500,
   E=4 1.886045/1.903348, E=8 1.931632/1.959461, E=16 1.940656/1.985393,
   E=32 1.940807/1.998509. Crossing: mincol_12 10^512 > 19^512 holds and
   mincol_8 10^512 > 19^512 fails, so E0 = 12 among the recorded heights.
   m = 5, E = 32: maxcol_32 < 2^256 and maxcol_32 256^256 >= 511^256, so 2/1
   is the smallest passing ladder upper and is vacuous, as stated. **Held.**
   The parenthetical "largest passing lower, smallest passing upper" is
   attacked in item 7.
6. **Chaining step, both directions, including the repaired range and its
   boundary (ii).** Re-derived. Write k - 1 = tL + r, 0 <= r < L, and chain
   windows after levels 1 + r, 1 + r + L, ..., all >= 1 so all in B. Lower:
   S_E(k) >= mincol^t S_E(1+r) >= mincol^t >= (num/den)^(tL) >=
   (num/den)^(k-L), using S_E >= 1 (balanced ray) and tL = k - 1 - r >= k - L.
   Upper: S_E(k) <= maxcol^t S_E(1+r) <= (num/den)^(tL) 2^r =
   (num/den)^k (den/num) (2 den/num)^r <= (num/den)^k (1/2)(2 den/num)^L <=
   (num/den)^k (2 den/num)^L, where the middle step needs 2 den/num >= 1, i.e.
   num/den <= 2 — exactly the repaired hypothesis, and the proof now states
   it. At the boundary num/den = 2 the bound reads S_E(k) <= 2^k (true by
   doubling) and the hypothesis maxcol < 2^L is satisfiable (the m = 5,
   E = 32 cell). For num/den > 2 the lower hypothesis is unsatisfiable
   (column sums are at most 2^L). Leg C tested both conclusions exactly for
   all k <= 4000 in all sixteen cells (log-slack at k = 4000 between 34.8 and
   445.2). **Held.**
7. **Extremal parenthetical "largest passing lower, smallest passing upper"
   audited in the claim's own units.** Over all rationals no largest passing
   lower exists (the passing set is {p/q : p/q < mincol^(1/L)}, with no
   maximum), and tighter rationals outside the evidence's ladder pass: for
   m = 3, E = 2, 181/104 > 5/3 passes the lower inequality and 325/186 < 7/4
   passes the upper (leg B lists one such pair for every cell). The sentence
   is true only relative to the threshold ladder in `evidence/main.py`, which
   the statement never names. **Defect on the statement surface, not
   load-bearing: Finding 1.**
8. **Telescoped death ledger (iii).** Re-derived from the move table for the
   untruncated cocycle: only jump levels lose never-dip mass, exactly the even
   extensions of the excess-0 words, so N_3(j) = 2 N_3(j-1) - [s_j = 1]
   g_(j-1)(0) and N_3(J)/2^J - N_3(2J)/2^(2J) = sum over jumps j in (J, 2J] of
   g_(j-1)(0)/2^j. Leg A checked first-dips at j = [jump] g_(j-1)(0) by
   enumeration (k <= 14/12) and the identity 1/2 + sum of jump terms +
   N/2^k = 1 exactly at every k <= 300 for both m. **Held.**
9. **Rate inputs as used (iii).** L497's statement gives N3(k) >=
   (19/10)^(k-512) for all k >= 1, which is c u^J at k = J (Fraction identity
   checked in leg C). L498's statement gives N3(k)^65 <= R^k and r3 = R^(1/65)
   < 1932/1000, so N3(k)/2^k < (1932/2000)^k = (483/500)^k; leg C re-verified
   65^65 1000^65 < 1932^65 24^24 41^41 and 1932/2000 = 483/500. The proof uses
   no more than the two statements say. As a base-case sanity check only, both
   inequalities hold for k <= 4000 on my own cocycle. **Held** as a
   conditional argument; the inputs are tier 0, see (e).
10. **Crossing J1 (iii).** Alternative integer form 4750000^J 10^512 >=
    2 * 4665780^J 19^512, monotone since 4750000 > 4665780; float estimate
    J* = 18408.596; exact: P(18409) true, P(18408) false, and P(0), P(1000),
    P(18000) false, P(30000) true; the card's integer form agrees at 18408 and
    18409. **Held.**
11. **Pigeonhole and per-E share collapse (iii).** Re-derived: for J >= J1,
    sum >= c u^J - vhat^(2J) >= (c/2) u^J by P(J); at most J jump levels in
    (J, 2J], so some jump j has g_(j-1)(0)/2^j >= (c/2) u^J / J. Then
    Shed_E(j) <= S_E(j-1) <= (2 den/num)^512 (num/den)^(j-1) by (ii), and
    dividing, using num/(2 den) < 1 and j - 1 >= J,
    Shed_E(j)/g_(j-1)(0) <= (2 den/num)^512 J (num/(2 den))^J (19/10)^512 (20/19)^J
    = (2 den/num)^512 (19/10)^512 J (10 num/(19 den))^J, exactly the stated
    constant; the base is < 1 iff num/den < 19/10; leg C checked 10 num < 19
    den holds for E in {2, 4, 5, 6} and fails for every other recorded m = 3
    height. Infinitely many distinct j arise since j > J. **Held.** (Leg C
    also records where the bound first drops below 1: J ~ 4931, 21126, 62905,
    447699 for E = 2, 4, 5, 6; at J1 it is exp(-1107), exp(47.9),
    exp(259.7), exp(350.0). The statement claims only the limit, so this is
    information, not a defect.)
12. **Uniformity failure at E0 = 12 (iii).** Re-derived: S_12(k) >=
    (19/10)^(k-512) for all k and S_12(k) <= C (num/den)^k with num/den <
    19/10 for all k are incompatible for large k; nesting carries the floor to
    all E >= 12; any L is covered because (ii)'s argument is L-independent.
    **Held.**
13. **Witnesses (iv).** Re-derived both inductions; leg A confirmed a_j =
    nu(j) on the balanced ray to j = 3000 and the all-ones excess
    j - nu(j) >= j(1 - 12/19) - 1 (m = 3), >= j(1 - 7/16) - 1 (m = 5), both
    nonnegative and unbounded, with 3^12 = 531441 > 524288 = 2^19 and
    5^7 = 78125 > 65536 = 2^16. **Held.**
14. **b-blindness (v).** Every defining object (nu, s, e, the matrices, the
    ceiling) is a function of m and the word only; the bijection holds for
    all odd b. Leg A's four-rig recount at exactly the stated horizons
    (k <= 14 for m = 3, k <= 12 for m = 5) agrees across b. **Held.**
15. **Evidence program: what it checks, exit codes, coverage.** Run verbatim
    from the claim directory with the checkout's `.venv` Python 3.12.13 and
    `PYTHONDONTWRITEBYTECODE=1`: `python3 evidence/main.py --quick` -> 20
    checks, `ALL CHECKS PASS`, exit 0, 0.106 s; `python3 evidence/main.py` ->
    37 checks, `ALL CHECKS PASS`, exit 0, 1.784 s (the card says 0.2 s and
    3.2 s; consistent). `Checker.finish` returns 0 iff at least one check ran
    and none failed. Coverage judgement: the evidence verifies the hypotheses
    of (ii) (the certificate inequalities, with extremality in the ladder)
    but never tests (ii)'s conclusions; the pre-repair statement was false
    while this evidence was green, and it would stay green under any future
    error in the chaining step. Leg C supplies that missing test to k = 4000.
    The (iii) leg checks the integer chain, not the analytic argument. Quick
    mode does not recompute window certificates. **Held with coverage
    limits: Finding 5.**
16. **Planted controls on a scratch copy of the evidence (Appendix D).**
    M0 unmutated: green in both modes. M1 recorded E = 6 upper replaced by
    17/9 (still < 19/10): `--quick` passes (exit 0), full mode fails the
    re-derivation check (exit 1). M2 J1 -> 18408: quick fails (exit 1).
    M3 subtle truncation bug (at jump levels keep both children of excess 0
    and shed excess 1 instead, so the mass law still holds): quick fails four
    checks (exit 1) via the brute-force cross-check. M4 block construction
    without the breakpoint-equality case: full fails the certificate
    re-derivation (exit 1). M5 product order reversed: passes both modes;
    harmless because the factor set is closed under reversal so mincol and
    maxcol are invariant (verified by the passing certificates), not a bug
    the claim could inherit. M8 certified set enlarged to include 7: quick
    fails (exit 1). M9 recorded E = 2 lower replaced by 8/5 (passes but not
    extreme): quick passes, full fails both the re-derivation and the
    extremality check. **Outcome:** every planted error that would make a
    statement sentence false is caught in full mode; quick mode cannot see
    certificate errors (Finding 5).
17. **Edge cases of the statement's own wording.** (a) The ledger identity
    has no S_E(0); it is a j >= 2 identity, which the Conventions paragraph
    makes explicit (Shed_E(1) = 0). (b) s_1 uses nu_m(0) = 1, so level 1 is a
    non-jump; the word "0" dies at level 1 not by a dip from 0 but because
    the base excludes it; the convention carries it as the 1/2 term. (c) In
    (iii) the symbol g_(j-1)(0) must mean the untruncated cocycle's vector
    (the E-fragment's g would make the share identically 1); the statement
    introduces g only for the fragment. Finding 2. (d) "Nothing is asserted
    for E in {7,...,11}" sits inside (iii) and refers to anti-coverage; (ii)
    does certify brackets at E = 7, 8. Not a defect. (e) (iii) names its
    inputs by source but does not use the word "conditional". Finding 4.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": **not present**. Every "for every k"
  in (i), (ii) is proved for every k by exact chaining; (iii) claims only a
  subsequence and says so.
- induction that presupposes termination: **not present**; the inductions in
  (i) and (iv) are on the level index with exact finite steps.
- probabilistic or averaging heuristics presented as proofs: **not present**;
  the pigeonhole in (iii) is an exact average-to-maximum inequality.
- circular use of a statement equivalent to the claim: **not present**; the
  rate inputs are separate claims and the block superset is L497(i), none
  equivalent to L115.
- exceptional sets dropped from density arguments: **not present**; the death
  ledger is an exact identity, and Shed/Esc are exact counts.
- finite verification cited as more than base-case coverage: **not present
  in the statement**; (i)-(iv) rest on proofs, and (v) states its finite
  horizons exactly. The evidence's small-k legs are correctly described as
  cross-checks.
- convergence of a relaxed or averaged system standing in for the actual
  objects: **not present**; the objects are exact word counts and residue
  classes.
- 2-adic conjugacy misuse (Collatz-specific): **not present**; the
  class-level statements are about residue classes mod 2^k via the exact
  Terras bijection, and no statement about integer orbits beyond parity
  prefixes is made.

Named patterns:

- Model-class transport instead of entailment: **inapplicable** (no axiom
  system or certificate class is classified).
- Uniformity over an infinite family from finitely many instances: **not
  present**; (ii)'s constants are per-E and per-L by construction, (iii) says
  the uniform-in-E form is open, and the crossing is a witnessed obstruction.
- Extremal claims audited in the claim's own units: **checked; defect filed
  (Finding 1)**: the "largest passing lower, smallest passing upper"
  parenthetical is true only relative to an unnamed finite ladder.
- Consequence sentences are claim surfaces: **checked**; each "so"/"hence"
  ((i) equality gate, (ii) bounds, (iii) share collapse and "no upper
  certificate at any L", (iv) "false already at E = 0", "exits every
  fragment") re-derived above and holds.
- Carry hypotheses actually used: **checked**; the chaining's hypothesis
  2 den/num >= 1 is now carried in the statement and proof; the pigeonhole
  carries "at most J jump levels"; the share step carries num/den < 19/10.
- A composition inherits its unproved premises: **checked; applies**. Parts
  (ii) and (iii) inherit L497(i), L497(iii), L498(b) and L498's isolating
  interval; (i) and (iv) class-level readings inherit the Terras bridge. All
  are tier 0. See (e).
- Reproducibility notes are claims: **checked, hold**: both rerun lines pass
  with exit 0; timings are at or below the card's; the mode descriptions on
  the card match what `main.py` runs; the (v) horizons match `check_semantic`.
- Verifier quotations are claims: **inapplicable to the reviewed surface**
  (the statement field quotes no verifier; the Standing prose was excluded
  from this review's subject).
- Verdict words spelled in full: **complied with** in this report.
- Certified-bracket functions fail loudly: **checked**; `nu_of`/`nu_list`,
  `_floor_theta` and `lift_class` are exact loops with no caps; `lift_class`
  asserts uniqueness at every bit; `_cmp_points` asserts 2^a != m^n.
- A harness leg with no failing input is decoration: **checked**; every leg
  has a failing input (planted controls M1-M4, M8, M9 exhibit them), except
  M5 which is invariant for a mathematical reason, and the all-ones
  escape-level leg, which only checks existence and monotonicity of a
  quantity the statement does not tabulate (weak but not tautological).
- A gate that reads caches instead of re-running is defective: **not
  present**; `main.py` recomputes everything from code on every run and reads
  no stored output.

Neighboring disciplines: no statistical inference is made (correlated-sample
discipline inapplicable); coverage matching under the evidence contract is
reported in Attack 15 and Finding 5.

## (c) Weakest steps, re-derived

1. **The repaired upper chaining (ii).** With k - 1 = tL + r, S_E(1 + r) <=
   2^r by the ledger, and maxcol^t < (num/den)^(tL): S_E(k) <= (num/den)^(k-1-r)
   2^r = (num/den)^k (den/num)^(1+r) 2^r = (num/den)^k (den/num)(2 den/num)^r.
   Since 2 den/num >= 1 and r <= L - 1, (2 den/num)^r <= (2 den/num)^(L-1), and
   (den/num)(2 den/num)^(L-1) = (1/2)(2 den/num)^L <= (2 den/num)^L. The
   stated bound follows with a spare factor 2. Without num/den <= 2 the step
   (2 den/num)^r <= (2 den/num)^(L-1) reverses; the repaired quantifier range
   is exactly what the argument needs.
2. **The share constant (iii).** Shed_E(j) <= S_E(j-1) (the shed is one entry
   of the previous vector); S_E(j-1) <= (2 den/num)^512 (num/den)^(j-1) by (ii)
   at k = j - 1; g_(j-1)(0) >= (c/2) u^J 2^j / J at the witnessed jump. Divide:
   (2 den/num)^512 (num/den)^(j-1) J / ((c/2) u^J 2^j) = (2 den/num)^512 J
   (num/(2 den))^(j-1) / (c u^J) <= (2 den/num)^512 J (num/(2 den))^J
   (19/10)^512 (20/19)^J = (2 den/num)^512 (19/10)^512 J (10 num/(19 den))^J,
   using j - 1 >= J and num/(2 den) < 1. The bound j <= 2J the proof mentions
   is not needed for this inequality but does bound J below by j/2, which is
   what makes the shares along the subsequence tend to 0 in j.
3. **The block superset (ii, from L497(i)).** s_(j+i) = floor((j+i) theta') -
   floor((j+i-1) theta') = 1 iff {(j+i-1) theta'} >= 1 - theta'. With
   P(d) = {d theta'} this is P(j) compared with P(-i) for i = 1..L, so the
   window after level j is constant on each arc of the circle cut by
   P(0), P(-1), ..., P(-L) (L+1 arcs), and P(j) is on no cut for j >= 1
   because (j + i) theta' is never an integer. Hence every window is one of
   the L+1 arc blocks. Leg B confirms 513 and 257 factors and set equality
   with the evidence's blocks.

## (d) Strongest attack

The strongest attack was on the repaired quantifier range of (ii)'s upper
implication and its boundary, since that is where the pre-repair statement
fell. I tried to make the conclusion fail with the hypothesis true: at
num/den = 2 the hypothesis maxcol_E < 2^L is satisfiable (the m = 5, E = 32
cell has maxcol_32 < 2^256), and the conclusion collapses to S_E(k) <= 2^k,
which the ledger guarantees; for 1 < num/den < 2 the re-derivation in (c)1
shows the conclusion holds with a spare factor 2 for every k, and leg C found
no violation at any k <= 4000 in any of the sixteen cells, with the upper
log-slack growing linearly in k. Attempting to exploit small k (the
pre-repair witness was k = 1): at k = 1 the bound is (2 den/num)^L (num/den)
>= 1 = S_E(1) whenever num/den <= 2, so the old witness is gone and no k < L
witness exists since (2 den/num)^L (num/den)^k = (2 den/num)^(L-k) 2^k
>= 2^k > 2^(k-1) >= S_E(k) for k <= L (doubling from S_E(1) = 1). The attack failed: the repaired
range is exactly the range the argument needs, and the boundary value 2 is
included correctly.

The second strongest attack aimed at (iii)'s exact integer crossing and its
monotone predicate by an alternative integer form and a float estimate; both
agree that P first holds at J = 18409, and the monotonicity driver 19 * 500^2
> 20 * 483^2 is exact. The attack failed.

## (e) Dependencies

Dependency reading used: `collatz/standing.md` at the frozen revision of
2026-09-18, which is also the live ledger at verdict filing (the checkout's
HEAD). Rows read (columns id | status | tier | lean), none carrying a stale
mark:

- **L497** (m3 survival growth floor): `proved | 0 |` — **author-recorded
  (tier 0)**. Consumed load-bearingly by (ii) for the block family and its
  superset property (L497(i)) and by (iii) for the floor N3(k) >=
  (19/10)^(k-512) (L497(iii)). The proof uses no more than L497 states.
- **L498** (m3 survival upper bound): `proved | 0 |` — **author-recorded
  (tier 0)**. Consumed load-bearingly by (iii) for N3(k)^65 <= R^k (L498(b))
  and r3 < 1932/1000 (the isolating interval). The proof uses no more than
  L498 states; the derived vhat = 483/500 is L498's own consequence.
- **L47** (survival Sturmian cocycle): `proved | 0 |` — **author-recorded
  (tier 0)**; not in the assignment's premise list nor in `depends_on`.
  Consumed by the proof's class-level readings in (i) and (iv) via its
  encoding bridge (iii) (the Terras bijection). I re-derived the bijection
  independently (Attack 3), so the mathematics does not rest on L47's
  unproved assertions, but as cited it is a tier-0 load-bearing citation for
  those clauses.
- **L115** itself: `proved | 0 |`.

Consequence for the audit: part (e) of the contract **fails at the current
standing** — every premise the proof's validity rests on is tier 0. This does
not bear on the mathematical verdict below (the argument is correct given its
inputs) but it means no tier 1 assertion is warranted for parts (ii), (iii)
or the class-level readings of (i) and (iv) until L497, L498 (and L47, or a
self-contained proof of the bijection on the card) stand at tier >= 1 without
a stale mark, or until (iii) and (ii) are restated as explicitly conditional
on the named inputs. The purely word-level content of (i), (iv) and all of
(v) consume no premise.

## Findings

1. **Statement surface: the extremal parenthetical is not well-defined as
   written.** Severity: medium. Load-bearing: no. Clause (ii) says the
   certified instances are the "largest passing lower, smallest passing
   upper". Over all rationals no largest passing lower exists (the passing
   set is {p/q < mincol_E^(1/L)}), and tighter rationals than the recorded
   ones pass: m = 3, E = 2: 181/104 > 5/3 satisfies mincol_2 104^512 >
   181^512 and 325/186 < 7/4 satisfies maxcol_2 186^512 < 325^512 (leg B
   gives one such pair per cell). The sentence is true only relative to the
   seventeen-entry threshold ladder in `evidence/main.py`, which the
   statement does not name; the proof does say "in the producer's threshold
   list". Repair: write "(extreme passing entries of the evidence's threshold
   ladder)" or name the ladder in the statement. Not a disproof: the theorem
   content of (ii) (the implications and the sixteen certificate
   inequalities) is unaffected.
2. **Statement surface: `g_(j-1)(0)` in (iii) is used for the untruncated
   cocycle while the statement introduces `g` only for the fragment.**
   Severity: low. Load-bearing: no. The only reading that makes the share
   non-trivial is the full-cocycle vector of L47/the proof; say so in (iii).
3. **Undisclosed consumed premise: the Terras encoding bridge (L47(iii)) is
   load-bearing for the class-level readings in (i) and (iv) and is neither in
   `depends_on` nor in the assignment's premise list.** Severity: medium as a
   disclosure/assignment defect; mathematically low, since the bijection is
   classical and re-derived in Attack 3. Load-bearing for the class-level
   clauses only. Repair: add L47 to `depends_on` or state the two-line proof
   of the bijection in `_proof.md`.
4. **Part (iii) is conditional on tier-0 inputs but reads as an unconditional
   THEOREM clause.** Severity: medium for standing exposure; not a
   mathematical defect. Load-bearing: yes for (iii). The statement names the
   inputs ("Inputs: L497 gives ..., L498 gives ...") without the word
   "conditional"; under the contract the conditional conclusion should be
   presented as conditional on its named inputs at their own standing.
5. **Evidence coverage: the evidence tests hypotheses, not conclusions, and
   quick mode cannot see certificate errors.** Severity: low. Load-bearing:
   no. (a) No leg tests (ii)'s conclusions against S_E(k); the pre-repair
   statement was false while the evidence was green, and a future chaining
   error would leave it green. Leg C (Appendix C) is such a test to k = 4000
   and could be adopted. (b) `--quick` skips `check_windows`, so a wrong
   recorded certificate (planted control M1, M9) passes quick mode; the card's
   description of quick mode is accurate about this, so it is a coverage
   note, not a misstatement.
6. **Informational: the share bound of (iii) is vacuous (greater than 1) at
   J1 for E in {4, 5, 6}** and first drops below 1 near J ~ 21 000, 63 000
   and 448 000 (E = 2: J ~ 4 900). Severity: none; the statement claims only
   the exponential limit, which holds.

No finding refutes any clause of the frozen statement.

## Verdict

**refutation-failed.** Every clause of the repaired statement survived: (i) in
full (word level by exact re-derivation and enumeration; class level by an
independent proof of the bijection); (ii) with the repaired quantifier range
1 < num/den <= 2, its boundary, and all sixteen certificate cells recomputed
by a structurally different route; (iii) as an exact argument from its two
named inputs, with J1 = 18409 confirmed by an alternative integer form, the
share constant re-derived, and the E0 = 12 incompatibility confirmed; (iv)
and (v) in full. The findings are statement-surface precision and disclosure
defects (Findings 1-4) and evidence-coverage notes (5, 6); none is a
counterexample or an unsupported load-bearing step.

Standing consequence, stated plainly: the verdict does not warrant tier 1 at
the current ledger, because contract part (e) fails — L497 and L498 (and the
bridge L47) are author-recorded, tier 0. A grader applying the contract can
record this review as refutation-failed on the mathematics with (e)
unsatisfied, to be re-read when the premises' standing changes or when (ii)
and (iii) are restated as explicitly conditional.

## Limitations

- L497's and L498's statements were read as stated and their evidence was not
  examined (outside the read set); their inequalities were sanity-checked
  only at k <= 4000 on my own cocycle, which is base-case coverage, not
  verification.
- (iii)'s existence claim "some jump j in (J, 2J] with g_(j-1)(0)/2^j >=
  (c/2) u^J / J for every J >= 18409" was verified as an argument; it was not
  instantiated numerically (that needs the full cocycle to level 36 818),
  and its truth is conditional on the two inputs.
- The (ii) conclusions were tested exactly only to k = 4000; beyond that they
  rest on the re-derived chaining argument.
- Leg B establishes the block family as the set of factors of a 120 000-level
  (m = 3) and 50 000-level (m = 5) prefix; that these are all factors of the
  infinite word follows from the L+1 count for Sturmian words together with
  the set equality with the circle-partition blocks, whose superset argument
  I re-derived but did not machine-check for arbitrary L.
- The evidence's timing lines were checked on one machine; timing is
  environment-dependent and only the "at or below" direction was confirmed.
- The exposure to the card's Standing prose (Independence section) is
  disclosed for the grader; I judge it did not influence the attacks, but the
  grader decides.

---

## Appendix A — leg A (`indep_small.py`)

```python
"""Reviewer leg A: independent small-horizon checks of L115 (i), (iv), (v)
and the death-ledger step of (iii). Own code; no import from the evidence.
Exact integers / Fractions only."""
import itertools
from fractions import Fraction

def nu(m, j):
    a = 0
    while m ** a <= 2 ** j:
        a += 1
    return a

def is_jump(m, j):
    return nu(m, j) == nu(m, j - 1) + 1

def excess_path(m, word):
    a, out = 0, []
    for j, w in enumerate(word, 1):
        a += w
        out.append(a - nu(m, j))
    return out

def dp(m, K, E):
    """Own implementation of the statement's E-fragment truncation.
    Returns dict k -> (S, shed, esc), shed/esc at k >= 2."""
    g = [0] * (E + 1); g[0] = 1
    rows = {1: (1, 0, 0)}
    for j in range(2, K + 1):
        if is_jump(m, j):
            shed, esc = g[0], 0
            g = [g[e] + (g[e + 1] if e < E else 0) for e in range(E + 1)]
        else:
            shed, esc = 0, g[E]
            g = [g[e] + (g[e - 1] if e > 0 else 0) for e in range(E + 1)]
        rows[j] = (sum(g), shed, esc)
    return rows

def full_dp(m, K):
    """Own untruncated cocycle: k -> (N, g0)."""
    g = [1]
    rows = {1: (1, 1)}
    for j in range(2, K + 1):
        if is_jump(m, j):
            g = [g[e] + (g[e + 1] if e + 1 < len(g) else 0) for e in range(len(g))]
        else:
            g = [g[e] + (g[e - 1] if e > 0 else 0) for e in range(len(g))] + [g[-1]]
        rows[j] = (sum(g), g[0])
    return rows

def brute(m, K, Emax):
    S, Shed, Esc, N, g0, firstdip = {}, {}, {}, {}, {}, {}
    for k in range(1, K + 1):
        N[k] = g0[k] = firstdip[k] = 0
        for E in range(Emax + 1):
            S[(E, k)] = Shed[(E, k)] = Esc[(E, k)] = 0
        for bits in itertools.product((0, 1), repeat=k):
            p = excess_path(m, bits)
            pre = p[:-1]
            pre_ok = k == 1 or min(pre) >= 0
            if min(p) >= 0:
                N[k] += 1
                if p[-1] == 0:
                    g0[k] += 1
            if pre_ok and p[-1] == -1:
                firstdip[k] += 1
            for E in range(Emax + 1):
                if min(p) >= 0 and max(p) <= E:
                    S[(E, k)] += 1
                if pre_ok and (k == 1 or max(pre) <= E):
                    if p[-1] == -1:
                        Shed[(E, k)] += 1
                    if p[-1] == E + 1:
                        Esc[(E, k)] += 1
    return S, Shed, Esc, N, g0, firstdip

def T(m, b, n):
    return (m * n + b) // 2 if n & 1 else n // 2

def parity_word(m, b, n, k):
    out = []
    for _ in range(k):
        out.append(n & 1)
        n = T(m, b, n)
    return out

fails = []
def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        fails.append(name)

for m, K in ((3, 14), (5, 12)):
    Emax = 10
    S, Shed, Esc, N, g0, firstdip = brute(m, K, Emax)
    full = full_dp(m, K)
    ok_words = ok_ledger = ok_types = ok_mono = ok_gate = ok_eq = True
    for E in range(Emax + 1):
        rows = dp(m, K, E)
        for k in range(1, K + 1):
            s, sh, es = rows[k]
            ok_words &= s == S[(E, k)]
            if k >= 2:
                ok_words &= sh == Shed[(E, k)] and es == Esc[(E, k)]
                ok_ledger &= s == 2 * rows[k - 1][0] - sh - es
                ok_types &= (sh == 0) if not is_jump(m, k) else (es == 0)
                ok_mono &= s >= rows[k - 1][0]
            if E >= 1:
                ok_mono &= s >= dp(m, K, E - 1)[k][0]
            ok_gate &= s <= N[k]
            ok_eq &= (s == N[k]) == (E >= k - nu(m, k))
    check(f'm={m}: (i) S/Shed/Esc = brute-force word counts, k<={K}, E<={Emax} (sheds/escapes at k>=2)', ok_words)
    check(f'm={m}: (i) ledger S(j)=2S(j-1)-Shed-Esc exact, Shed=0 at non-jump, Esc=0 at jump', ok_ledger and ok_types)
    check(f'm={m}: (i) S_E(k) nondecreasing in k and in E', ok_mono)
    check(f'm={m}: (i) S_E(k) <= N_m(k), equality iff E >= k - nu_m(k)', ok_gate and ok_eq)
    ok_full = all(full[k][0] == N[k] and full[k][1] == g0[k] for k in range(1, K + 1))
    ok_loss = all(firstdip[k] == (g0[k - 1] if is_jump(m, k) else 0) for k in range(2, K + 1))
    check(f'm={m}: (iii-step) own full cocycle = brute N, g0; first-dips at j = [jump] g_(j-1)(0)', ok_full and ok_loss)
    # Terras bijection and semantic recount, both signs of b
    for b in (1, -1):
        ok_bij = ok_sem = ok_ray = ok_inv = True
        for k in range(1, K + 1):
            words = {}
            for r in range(1 << k):
                w = tuple(parity_word(m, b, r, k))
                words.setdefault(w, []).append(r)
            ok_bij &= len(words) == (1 << k) and all(len(v) == 1 for v in words.values())
            # class invariance: representative shift by +-2^k gives the same word
            for r in (0, 1, (1 << k) - 1, 5 % (1 << k)):
                ok_inv &= tuple(parity_word(m, b, r + (1 << k), k)) == tuple(parity_word(m, b, r - (1 << k), k)) == tuple(parity_word(m, b, r, k))
            for E in range(Emax + 1):
                cnt = sum(1 for w in words if min(excess_path(m, w)) >= 0 and max(excess_path(m, w)) <= E)
                ok_sem &= cnt == S[(E, k)]
            ray = tuple([1] + [1 if is_jump(m, j) else 0 for j in range(2, k + 1)])
            ok_ray &= ray in words and len(words[ray]) == 1
        check(f'({m},{b:+d}): Terras bijection residues mod 2^k <-> parity words, k<={K}; class invariance of the word', ok_bij and ok_inv)
        check(f'({m},{b:+d}): (v) residue-class counts confined to [0,E] = S_E(k), k<={K}, E<={Emax}', ok_sem)
        check(f'({m},{b:+d}): (iv) balanced ray realized by exactly one class mod 2^k, k<={K}', ok_ray)

# death ledger telescoping identity to k = 300 (own full cocycle)
for m in (3, 5):
    K = 300
    full = full_dp(m, K)
    ok = True
    total = Fraction(1, 2)
    for j in range(2, K + 1):
        if is_jump(m, j):
            total += Fraction(full[j - 1][1], 2 ** j)
        ok &= total + Fraction(full[j][0], 2 ** j) == 1
        ok &= full[j][0] == 2 * full[j - 1][0] - (full[j - 1][1] if is_jump(m, j) else 0)
    check(f'm={m}: (iii-step) 1/2 + sum jump g_(j-1)(0)/2^j + N(k)/2^k = 1 exactly for every k<={K}', ok)

# witnesses at long horizon
for m, p, q in ((3, 12, 19), (5, 7, 16)):
    K = 3000
    a, ok_ray, ok_ones, ok_cert = 0, True, True, m ** p > 2 ** q
    nuj = 1
    for j in range(1, K + 1):
        if j > 1 and is_jump(m, j):
            nuj += 1
        assert nuj == nu(m, j)
        a += 1 if j == 1 else (1 if is_jump(m, j) else 0)
        ok_ray &= a == nuj
        ex = j - nuj
        ok_ones &= ex >= 0 and Fraction(ex) >= Fraction(j * (q - p), q) - 1
    check(f'm={m}: (iv) balanced ray a_j = nu(j) to j={K}; all-ones excess >= j(1-{p}/{q})-1 >= 0; {m}^{p} > 2^{q}', ok_ray and ok_ones and ok_cert)

print('LEG A:', 'ALL PASS' if not fails else f'{len(fails)} FAIL')
raise SystemExit(0 if not fails else 1)
```

## Appendix B — leg B (`indep_windows.py`)

```python
"""Reviewer leg B: window certificates of L115 (ii) by a different route.
Blocks = distinct length-L factors of the actual driving word collected
from a long prefix (not the circle partition); column sums by packed
forward propagation (all starting excesses in one big integer, slot
width 600 bits), not the backward row pass. Cross-route: the factor set
is compared with the evidence's interval_blocks as a set."""
import math, sys, os
from fractions import Fraction
sys.path.insert(0, os.environ['L115_EVIDENCE'])
from util.fragments import interval_blocks, colsums_over_block  # cross-route only

SLOT = 600

def driving_prefix(m, n):
    """arr[i] = s_{i+2} for i = 0..n-2 (s_j = 1 iff nu(j) = nu(j-1)+1),
    via nu(j-1) power bit_length: m^nu < 2^j iff bit_length(m^nu) <= j."""
    out = []
    nu, p = 1, m           # nu(1) = 1, p = m^nu
    assert m > 2
    for j in range(2, n + 1):
        if p.bit_length() <= j:   # m^nu(j-1) < 2^j  =>  jump at j
            out.append('1'); nu += 1; p *= m
            assert p.bit_length() > j
        else:
            out.append('0')
    return ''.join(out)

def colsums_forward(block, E):
    """colsum(start e) for e = 0..E over block, forward, packed."""
    V = [1 << (SLOT * e) for e in range(E + 1)]   # V[cur] packs counts by start
    for ch in block:
        if ch == '0':      # non-jump: cur -> cur (even), cur -> cur+1 (odd); E->E+1 escapes
            V = [V[e] + (V[e - 1] if e > 0 else 0) for e in range(E + 1)]
        else:              # jump: cur -> cur (odd), cur -> cur-1 (even); 0->-1 dips
            V = [V[e] + (V[e + 1] if e < E else 0) for e in range(E + 1)]
    tot = sum(V)
    mask = (1 << SLOT) - 1
    return [(tot >> (SLOT * e)) & mask for e in range(E + 1)]

THRESH = [(2,1),(511,256),(255,128),(127,64),(63,32),(39,20),(19,10),(243,128),(17,9),(15,8),(28,15),(9,5),(7,4),(5,3),(8,5),(3,2),(1,1)]
CERTS = {
 (3, 512): {2:((5,3),(7,4)), 4:((9,5),(28,15)), 5:((28,15),(17,9)), 6:((15,8),(243,128)),
            7:((15,8),(39,20)), 8:((17,9),(39,20)), 12:((19,10),(39,20)), 16:((19,10),(39,20)),
            24:((19,10),(63,32)), 32:((19,10),(63,32)), 48:((19,10),(255,128))},
 (5, 256): {2:((7,4),(9,5)), 4:((15,8),(39,20)), 8:((19,10),(63,32)), 16:((19,10),(255,128)), 32:((19,10),(2,1))},
}
fails = []
def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok: fails.append(name)

results = {}
for (m, L), certs in CERTS.items():
    n = 120000 if m == 3 else 50000
    arr = driving_prefix(m, n)
    factors = {arr[i:i + L] for i in range(0, len(arr) - L + 1)}
    check(f'm={m}, L={L}: distinct length-L factors of the driving word in a prefix of {n} levels = L+1 = {L+1}', len(factors) == L + 1)
    ev_blocks = {''.join(map(str, w)) for w in interval_blocks(m, L)}
    check(f'm={m}, L={L}: factor set == evidence interval-block set (cross-route)', factors == ev_blocks)
    # E = 0 sanity: only the balanced path is confined => every column sum 1
    check(f'm={m}, L={L}: E=0 column sums all equal 1 on every block', all(colsums_forward(w, 0) == [1] for w in factors))
    for E, (lo_rec, up_rec) in sorted(certs.items()):
        mincol = maxcol = None
        for w in factors:
            cs = colsums_forward(w, E)
            lo, hi = min(cs), max(cs)
            mincol = lo if mincol is None else min(mincol, lo)
            maxcol = hi if maxcol is None else max(maxcol, hi)
        # cross-route on a few blocks
        sample = sorted(factors)[:5]
        xr = all(colsums_forward(w, E) == colsums_over_block(tuple(map(int, w)), E) for w in sample)
        lo_pass = mincol * lo_rec[1] ** L > lo_rec[0] ** L
        up_pass = maxcol * up_rec[1] ** L < up_rec[0] ** L
        i_lo, i_up = THRESH.index(lo_rec), THRESH.index(up_rec)
        lo_ext = i_lo == 0 or not (mincol * THRESH[i_lo-1][1] ** L > THRESH[i_lo-1][0] ** L)
        up_ext = i_up == len(THRESH)-1 or not (maxcol * THRESH[i_up+1][1] ** L < THRESH[i_up+1][0] ** L)
        r_lo = math.exp(math.log(mincol) / L); r_hi = math.exp(math.log(maxcol) / L)
        # a tighter NON-ladder rational that also passes (denominator <= 200)
        tight_lo = tight_up = None
        for q in range(1, 201):
            p = math.floor(r_lo * q)
            if Fraction(p, q) > Fraction(*lo_rec) and mincol * q ** L > p ** L:
                if tight_lo is None or Fraction(p, q) > tight_lo: tight_lo = Fraction(p, q)
            p = math.ceil(r_hi * q)
            if Fraction(p, q) < Fraction(*up_rec) and Fraction(p, q) > 1 and maxcol * q ** L < p ** L:
                if tight_up is None or Fraction(p, q) < tight_up: tight_up = Fraction(p, q)
        results[(m, L, E)] = (mincol, maxcol, r_lo, r_hi, tight_lo, tight_up)
        check(f'm={m}, L={L}, E={E}: recorded lower {lo_rec[0]}/{lo_rec[1]} passes (mincol den^L > num^L), upper {up_rec[0]}/{up_rec[1]} passes (maxcol den^L < num^L), both ladder-extreme; cross-route colsums agree  [mincol^(1/L)={r_lo:.6f}, maxcol^(1/L)={r_hi:.6f}; tighter non-ladder passing: lower {tight_lo}, upper {tight_up}]', lo_pass and up_pass and lo_ext and up_ext and xr)
    if m == 3:
        cert_set = sorted(E for E in certs if 10 * certs[E][1][0] < 19 * certs[E][1][1])
        check(f'm=3: certified set (recorded upper < 19/10) = {cert_set}', cert_set == [2, 4, 5, 6])
        # crossing: E0 = 12 is the least recorded E whose mincol reaches 19/10; E = 8 does not
        m12, m8 = results[(3,512,12)][0], results[(3,512,8)][0]
        check('m=3: crossing — mincol_12 10^512 > 19^512 holds and mincol_8 10^512 > 19^512 fails', m12 * 10**512 > 19**512 and not (m8 * 10**512 > 19**512))
        # vacuity remark for the m=5 E=32 cell is checked below
    else:
        mx32 = results[(5,256,32)][1]
        check('m=5, E=32: maxcol_32 < 2^256 (hypothesis of 2/1 holds) and maxcol_32 256^256 >= 511^256 (511/256 fails): the 2/1 upper is vacuous as the statement says', mx32 < 2**256 and mx32 * 256**256 >= 511**256)
print('LEG B:', 'ALL PASS' if not fails else f'{len(fails)} FAIL')
raise SystemExit(0 if not fails else 1)
```

## Appendix C — leg C (`indep_bounds.py`)

```python
"""Reviewer leg C: (ii) implications tested exactly at k <= 4000 for all
sixteen certified cells (the evidence never tests the conclusions), the
(iii) integer chain in a different integer form, share constants, and
small-k sanity of the two rate inputs. Own code, exact integers."""
import math
from fractions import Fraction
fails = []
def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok: fails.append(name)

def jumps(m, K):
    """is_jump[j] for j = 2..K via bit_length rule."""
    J = [None, None]; nu, p = 1, m
    for j in range(2, K + 1):
        if p.bit_length() <= j: J.append(True); nu += 1; p *= m
        else: J.append(False)
    return J

def S_table(m, K, E, J):
    g = [0] * (E + 1); g[0] = 1; S = [None, 1]
    for j in range(2, K + 1):
        if J[j]: g = [g[e] + (g[e + 1] if e < E else 0) for e in range(E + 1)]
        else:    g = [g[e] + (g[e - 1] if e > 0 else 0) for e in range(E + 1)]
        S.append(sum(g))
    return S

def full_table(m, K, J):
    g = [1]; N = [None, 1]
    for j in range(2, K + 1):
        if J[j]: g = [g[e] + (g[e + 1] if e + 1 < len(g) else 0) for e in range(len(g))]
        else:    g = [g[e] + (g[e - 1] if e > 0 else 0) for e in range(len(g))] + [g[-1]]
        N.append(sum(g))
    return N

CERTS = {
 (3, 512): {2:((5,3),(7,4)), 4:((9,5),(28,15)), 5:((28,15),(17,9)), 6:((15,8),(243,128)),
            7:((15,8),(39,20)), 8:((17,9),(39,20)), 12:((19,10),(39,20)), 16:((19,10),(39,20)),
            24:((19,10),(63,32)), 32:((19,10),(63,32)), 48:((19,10),(255,128))},
 (5, 256): {2:((7,4),(9,5)), 4:((15,8),(39,20)), 8:((19,10),(63,32)), 16:((19,10),(255,128)), 32:((19,10),(2,1))},
}
K = 4000
for (m, L), certs in CERTS.items():
    J = jumps(m, K)
    for E, ((ln, ld), (un, ud)) in sorted(certs.items()):
        S = S_table(m, K, E, J)
        ok_lo = ok_up = True
        slack_lo = slack_up = None
        for k in range(1, K + 1):
            # lower: S >= (num/den)^(k-L)
            if k >= L: ok_lo &= S[k] * ld ** (k - L) >= ln ** (k - L)
            else:      ok_lo &= S[k] * ln ** (L - k) >= ld ** (L - k)
            # upper: S <= (2 den/num)^L (num/den)^k  <=>  S num^L den^k <= (2den)^L num^k
            ok_up &= S[k] * un ** L * ud ** k <= (2 * ud) ** L * un ** k
        # log-slack at k = K for the record
        slack_lo = math.log(S[K]) - (K - L) * math.log(ln / ld)
        slack_up = L * math.log(2 * ud / un) + K * math.log(un / ud) - math.log(S[K])
        check(f'm={m}, L={L}, E={E}: (ii) conclusions hold exactly for all k<={K}: S_E(k) >= ({ln}/{ld})^(k-L) and S_E(k) <= (2*{ud}/{un})^L ({un}/{ud})^k  [log-slack at k={K}: lower {slack_lo:.1f}, upper {slack_up:.1f}]', ok_lo and ok_up)

# (iii) integer chain, alternative integer form: P(J) <=> 4750000^J 10^512 >= 2 * 4665780^J 19^512
A, B = 19 * 500 ** 2, 20 * 483 ** 2
check(f'monotonicity driver 19*500^2 = {A} > 20*483^2 = {B}', A > B)
def P(J): return A ** J * 10 ** 512 >= 2 * B ** J * 19 ** 512
Jstar = (math.log(2) + 512 * math.log(19 / 10)) / math.log(A / B)
check(f'float estimate of the crossing J* = {Jstar:.3f} lies in (18408, 18409]', 18408 < Jstar <= 18409)
check('exact: P(18409) true, P(18408) false, P(0), P(1000), P(18000) false, P(30000) true', P(18409) and not P(18408) and not P(0) and not P(1000) and not P(18000) and P(30000))
# equivalence of the two integer forms at the crossing
def P_card(J): return 19 ** J * 10 ** 512 * 500 ** (2 * J) >= 2 * 20 ** J * 19 ** 512 * 483 ** (2 * J)
check('card integer form agrees with the alternative form at J = 18408, 18409', P_card(18409) == P(18409) and P_card(18408) == P(18408))
# L498 constant and the vhat derivation
R_num, R_den = 65 ** 65, 24 ** 24 * 41 ** 41
check('R = 65^65/(24^24 41^41) < (1932/1000)^65 (L498 isolating interval, upper end)', R_num * 1000 ** 65 < 1932 ** 65 * R_den)
check('vhat: (1932/1000)/2 = 483/500 exactly', Fraction(1932, 1000) / 2 == Fraction(483, 500))
check('c u^J = (19/10)^(J-512) / 2^J identity at J = 700 (Fraction)', Fraction(10, 19) ** 512 * Fraction(19, 20) ** 700 == Fraction(19, 10) ** (700 - 512) / 2 ** 700)
# share constants
ups = {E: CERTS[(3, 512)][E][1] for E in CERTS[(3, 512)]}
check('share base 10 num < 19 den exactly for E in {2,4,5,6} among the recorded m=3 uppers', sorted(E for E in ups if 10 * ups[E][0] < 19 * ups[E][1]) == [2, 4, 5, 6])
# where the share bound first drops below 1 (float logs), for the record
for E in (2, 4, 5, 6):
    un, ud = ups[E]
    const = 512 * math.log(2 * ud / un) + 512 * math.log(1.9)
    base = math.log(10 * un / (19 * ud))
    J = 1
    while const + math.log(J) + J * base >= 0: J = int(J * 1.5) + 1
    lo, hi = J // 2, J
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if const + math.log(mid) + mid * base < 0: hi = mid
        else: lo = mid
    print(f'      info: E={E}, upper {un}/{ud}: share bound < 1 first at J ~ {hi} (bound at J1=18409 is exp({const + math.log(18409) + 18409*base:.1f}))')
# sanity of the rate inputs at small k (base-case coverage only; L497/L498 are consumed, not verified)
J3 = jumps(3, K); N3 = full_table(3, K, J3)
ok_floor = all((N3[k] * 10 ** (k - 512) >= 19 ** (k - 512)) if k >= 512 else (N3[k] * 19 ** (512 - k) >= 10 ** (512 - k)) for k in range(1, K + 1))
ok_upper = all(N3[k] ** 65 * R_den ** k <= R_num ** k for k in range(1, K + 1))
check(f'sanity (not a verification of L497/L498): N_3(k) >= (19/10)^(k-512) and N_3(k)^65 <= R^k for k<={K}', ok_floor and ok_upper)
# telescoped ledger vs c u^J for J <= 2000 (P false there; report the ratio)
g0 = None
print('LEG C:', 'ALL PASS' if not fails else f'{len(fails)} FAIL')
raise SystemExit(0 if not fails else 1)
```

## Appendix D — planted controls

Applied to a scratch copy of `evidence/main.py` and `evidence/util/fragments.py`
(the checkout was never modified), run with the checkout root on `PYTHONPATH`
so the shared `tools` harness resolves, in `--quick` and full modes:

- M1: `6: ((15, 8), (243, 128))` -> `6: ((15, 8), (17, 9))` in `CERTS_M3`.
- M2: `J1 = 18409` -> `J1 = 18408`.
- M3: in `truncated_levels`, at jump levels set `shed = g[1]`, keep both
  children of excess 0 (`g[0] *= 2`) and drop the `g[1]` flow into excess 0,
  so the mass law `n_after == 2 n_before - shed - esc` still holds.
- M4: in `interval_blocks`, drop `y == -1 or` from the letter rule.
- M5: in `colsums_over_block`, iterate `for ch in block` instead of
  `reversed(block)`.
- M8: `CERTIFIED_SET = (2, 4, 5, 6)` -> `(2, 4, 5, 6, 7)`.
- M9: `2: ((5, 3), (7, 4))` -> `2: ((8, 5), (7, 4))` in `CERTS_M3`.

Outcomes are recorded under Attack 16.

## Appendix E — evidence transcripts (verbatim summary lines)

`python3 evidence/main.py --quick`: 20 `[ok]` lines, `ALL CHECKS PASS (20 checks)`, exit 0, 0.106 s wall.
`python3 evidence/main.py`: 37 `[ok]` lines, `ALL CHECKS PASS (37 checks)`, exit 0, 1.784 s wall.
Interpreter: the checkout's `.venv` Python 3.12.13; `PYTHONDONTWRITEBYTECODE=1`; working directory the claim folder.

Reviewer: fresh-context session, Claude Fable 5.1.
