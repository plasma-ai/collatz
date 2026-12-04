---
name: theory/g2_divergence/div/L326_mod3_sieved_packing_cap
desc: |
  L326 (the mod-3 sieved packing cap): on distinct-value positive
  orbits ln P_k <= ln(10/9) + 1/3 + (1/9) ln(3k-2) -- the known
  log growth rate cut by 1/3 via the mod-3 lemma. Corollaries:
  y_p = O(p^{1/9}), banking rate <= (2/5) ln, corridor exponent
  8/9, ninth-power peak law M >= 34.7 r^9 - 5 (window form),
  doubling price O* >= 6247 on >= 41 windows (vs unsieved 1266),
  and the separate cap: 1266 orbit-realizable values >= 41 reach
  dividend at most 1.687 < 2. Proved; map: T / Syracuse odd points.
tags: []
sources: []
id: L326
statement: |
  Let (x_j) be the odd points of a positive T-orbit (T(x) = (3x+1)/2
  for odd x, x/2 for even x; odd points in Syracuse form as in L325)
  with pairwise distinct values (e.g. any divergent orbit), and
  P_k = prod_{j<k} (1 + 1/(3 x_j)). GLOBAL CAP: for every k >= 1,
  P_k <= (10/9) e^{1/3} (3k-2)^{1/9} < (1552/1000)(3k-2)^{1/9},
  i.e. ln P_k <= ln(10/9) + 1/3 + (1/9) ln(3k-2). WINDOW FORM
  (>= 41): a window of O odd points, pairwise distinct, all >= 41,
  at most one divisible by 3, has dividend
  Q_w <= (136/135) e^{1/120} ((3O+37)/40)^{1/9}. COROLLARIES:
  (i) on divergent orbits y_p <= x_0 (10/9) e^{1/3} (3p-2)^{1/9}
  = O(p^{1/9}); (ii) sum_{j<p} 1/x_j <= (18/5) ln P_p <
  1581/1000 + (2/5) ln(3p-2) -- the reciprocal-sum banking rate is
  <= (2/5) ln; (iii) for p >= 2, max_{j<p} x_j >= 3p-5, and at that
  argmax time R_j = x_j/y_j >=
  (3p-5) / (x_0 (10/9) e^{1/3} (3p-2)^{1/9}) -- corridor exponent
  8/9 (display: > 1.7 p^{8/9}/x_0 for large p); (iv) NINTH-POWER
  PEAK LAW (window form): a window with all odd values >= 41, at
  most one divisible by 3, and dividend >= r has peak
  M >= 40 (135/136)^9 e^{-3/40} r^9 - 5 >= (347/10) r^9 - 5; the
  minimal peak reaching dividend 2 under the sieve is exactly 18775
  (vs 2571 unsieved); (v) DOUBLING PRICE: at least O* = 6247
  distinct odd values >= 41 (at most one divisible by 3) are needed
  for a window dividend >= 2 -- the exact minimum of the sieved
  extremal packing (6676 if the window holds no 3-multiple) --
  vs the unsieved >= 41 packing price 1266 (a 4.93x lift); and
  SEPARATELY, 1266 pairwise-distinct odd values >= 41 with at most
  one divisible by 3 reach dividend at most 1687/1000 < 2, so the
  unsieved packing price is unreachable by actual orbit windows.
  All displayed constants are certified by exact integer power
  comparisons (e-bracket = partial factorial sum to 12 + tail;
  e^{1/3} < 1396/1000; e^{3/40} < 1078/1000). [map: T; odd points
  in Syracuse form; the >= 41 window scope of (iv), (v) and the
  final cap is load-bearing -- small-odd packings double far
  cheaper]
status: proved
tier: 0
lean: Collatz.L326.claim
depends_on:
  - L325
created: 2026-07-23T23:20:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/g2_divergence/div/L326_mod3_sieved_packing_cap

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_proof|_proof]]: Proof of L326: the sieve step (one factor <= 10/9, the rest
dominated by coprime-3 odds m_i >= 3i+1), the integral bracket
giving the 1/9 log rate, the >= 41 window form, the five
corollaries, and exact rational certification of every displayed
constant.

[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/_index|evidence/]]: Machine evidence for L326: exact rational certification of every
displayed constant (e-bracket, cube and 40th-power comparisons,
the alternating-series ln(10/9) bound), the 9th-power cap forms
on the extremal packings, the peak-law count bound, the exact
extremal minima (1266/6247/6676/2571/18775), the 1266-value
dividend cap, and the in-vivo 26623 climb check (can-fail leg).
Exact integer/Fraction arithmetic; exit 0 = green.

***

**Significance.** The first congruence layer of the reciprocal-sum
floor program, and the lane's pricing instrument. The mod-3 lemma of
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
(consumed as clause (b) there: at most one odd point of a positive
orbit is divisible by 3) turns the trivial distinct-odd-values
packing bound into a sieved one: the admissible value multiset thins
from all odds to odds coprime to 3, and the growth cap on the product
P_k -- hence, through L325's five-way equivalence, on the reciprocal
sum, the renormalized value y_p, and the clock ratios R_j -- drops
its log rate by exactly 1/3. Every counting route of the lane prices
its arithmetic through this cap: the peak law and doubling price make
"cheap" divergence-shaped windows quantitatively expensive (a window
must bank ninth-power peaks for linear dividend growth), and the
final clause retires a nominal target: the unsieved packing price of
1266 values, which reaches dividend 2 *by construction of the free
packing*, is strictly unreachable by orbit windows -- real windows of
that count cap at 1687/1000.

**What this claim does NOT assert.** The sieve does not close the floor: the cap
still permits ln-growth of sum 1/x_j, and the structural localization of
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]] proves that
no packing/sieve argument of any modulus can do better than constants. Only the
first congruence layer (mod 3) is exploited; the successor-pair constraints at
mod 9/27 are a recorded but unexplored route (the
[[research/g2_divergence/div/mod3_sieved_packing_cap_l326/doors/mod9_27_successor_sieve/_index|mod9_27_successor_sieve]]
door), pre-capped to constants-only yield by L327. Constants are certified, not
optimized. Nothing here claims which occupancies orbits realize.

**Statement notes (fidelity).** The source statement carries a sixth
corollary, an in-vivo consistency check (the climb prefix of the
orbit of 26623 -- 109 odd points, all >= 41 -- obeys the window cap);
that is an evidence leg, not a mathematical corollary, and is filed
here as a can-fail check in [evidence/](evidence/) rather than in the
statement. The final clause's ">= 41" window scope and its separation
from the free-packing price 1266 follow the source's recorded
statement repair: the free packing reaches dividend 2 by definition,
so the 1687/1000 cap is meaningful only as the separate
orbit-realizable statement, and without the >= 41 scope the doubling
price is false. Context rows compared but not consumed: the
unconditional growth cap ln P_p <= 1/2 + (1/6) ln p on divergent
orbits ([[theory/wall/drift/L63_quantified_drift_floor/_index|L63]] (ii), tier 1,
filed in the sharper odd-count form 1/2 + (1/6) ln k_p; compared against,
not consumed) is what "log rate cut by 1/3" is measured
against, via
(18/5) ln P_p: L63(ii) gives banking rate (3/5) ln, this cap gives
(2/5) ln. The corridor corollary (iii) has the same conclusion shape
as the excursion-profile corridor of
[[theory/g2_divergence/b1/L192_bs4_excursion_profile/_index|L192]] (which
records the L189-lineage corridor max R_j > p^{5/6}/(4.947 x_0) --
linked as conclusion-shape context, not consumed) with a sharper
exponent 8/9 vs 5/6; the regime-band content of that lineage is
untouched here.

**Proof shape.** [_proof.md](_proof.md) re-derives everything
self-contained: the sieve step (one factor <= 10/9, the rest
dominated by the coprime-3 odds m_i >= 3i+1), the integral bracket,
the >= 41 window variant (m_i >= 3i+40, single 3-multiple >= 45), the
five corollaries, and the exact rational certifications of every
displayed constant (the e-bracket, the cube and 40th-power
comparisons, and the alternating-series bound for ln(10/9)). The
extremal packing minima (6247, 6676, 1266, 18775, 2571) are exact
minima computed by monotone accumulation, reproduced in
[evidence/](evidence/).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L326 as the pricing instrument of its floor lane: the mod-3 sieve that
cuts the packing cap's log rate by a third and makes divergence-shaped
windows ninth-power expensive]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), with the doubling-price scope repair and the
in-vivo corollary's relocation to evidence declared in the statement
notes above. The declaration named in the `lean:` field,
`Collatz.L326.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); no
`Fidelity.lean` pins and no independent whole-statement fidelity audit are
retained. The claim is recorded by its author (tier 0). This card
describes a fresh-context refutation review that matched the statement to the
row of record including the repaired ">= 41" window scope, the free-packing/
orbit-realizable separation, and the relocated sixth corollary; re-derived
every load-bearing step hostilely (the m_i/m'_i closed forms, the sieve step
through the k-1 -> k extension and the no-3-multiple case, both integral
brackets, the alternating-series ln(10/9) bound, the banking constant
1919/1215 < 1.581, the count bound O <= (M-32)/3, the e-bracket fraction
verified equal to the factorial sum plus tail, and the cube and 40th-power
cross-multiplications down to 40 (135/136)^9/1.078 >= 34.7); found both
evidence modes green with a designed-teeth leg and four mutation probes
convicting red and fast; checked the doors and the carried audit history
against the old fence; and mounted three original attacks (a fresh greedy
recomputation of all extremal minima, a SHARPER-than-filed cap verification
against certified lower brackets closing the ~1.1e-4 relative slack where a
violation could have hidden, and a real-orbit window hunt -- all 14,681
maximal all->=41 windows over odd seeds below 60000 obey the ninth-power
window cap, none violating the at-most-one-3-multiple hypothesis in vivo) --
that failed to refute the claim. The review's evidence-tightness finding is
folded in [evidence/](evidence/) as it stands: the cap legs verify against
the certified lower brackets (e_lo and 5389/5000 <= e^{3/40}), so the filed
inequalities hold with genuine margin rather than up to bracket slack. The
review's harness is retained verbatim under
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier. The
premise
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](b)
is consumed at the standing on its own card: it reads tier 1 on the
refutation review and grade filed under its card at
`evidence/verify/refutation_review_3/`, the record for its repaired
statement.

**Sharp-constant note (tier 0, kernel-anchored).** The filed GLOBAL CAP
constant (10/9) e^{1/3} = 1.550680... is provably not sharp: the sharper
constant 40/27 = 1.481481... is kernel-certified beside it
(`lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/GlobalCapSharp.lean`,
which recovers the filed cap as a corollary); the true constant is 4/3
(computational), and the per-term supremum is 1/ln(4/3) = 3.4760...
(independently reconfirmed). This is a constants note, not a statement
repair: the statement of record keeps its certified displayed constants
(certified, not optimized — this card's own discipline), and any tightening
is a separate act, through the same exact integer-power
certification.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/` of an
  independent fresh-context refutation review (subject date, paths,
  verdict) graded by a separate grader; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
- [ ]
  [[research/g2_divergence/div/mod3_sieved_packing_cap_l326/doors/mod9_27_successor_sieve/_index|mod9_27_successor_sieve]]
  (dormant): successor-pair constraints at mod 9/27, never explored beyond the
  pricing note; pre-capped by
  [[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]] to
  constants-only yield.
- [ ] The evidence page gives the rerun line as bare `python3 main.py` from
  the evidence folder. `main.py` imports the shared `tools` package, so that
  line runs only where the repository environment is active. Giving it as
  `uv run --no-sync python <path to main.py>` from the repository root, as
  L325's evidence page does, would close this.

**Next:**
1. Open
   [[research/g2_divergence/div/mod3_sieved_packing_cap_l326/doors/mod9_27_successor_sieve/_index|mod9_27_successor_sieve]]
   only when a consumer needs sharper prices: L327's localization proves the
   yield is constants, never closure of the floor.
2. Constants are certified, not optimized -- tighten displayed
   constants only on demand from a consuming claim, through the
   same exact integer-power certification discipline.

## Research

Approaches and exploratory work concerning L326 are collected in
[[research/g2_divergence/div/mod3_sieved_packing_cap_l326/_index|its research collection]].
