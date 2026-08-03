---
name: g2_divergence/div/L325_divclose_equivalence_package
desc: |
  L325 (DIV-CLOSE setup and the equivalence package): divergence
  basics (unbounded iff x_k -> inf; distinct values), the mod-3
  lemma (at most one odd point of a positive orbit -- necessarily
  the first -- divisible by 3), the five-way equivalence for the
  reciprocal-sum floor with exact two-sided constants, and the
  self-contained DIV-CLOSE form (floor => finitely many W-tame
  times, every W). The setup claim of the reciprocal-sum floor
  program. Proved; map: T / Syracuse odd points.
tags: []
sources: []
id: L325
statement: |
  Let T(x) = (3x+1)/2 for odd x, x/2 for even x, on Z_{>=1}; the odd
  points of a positive T-orbit are its successive odd values
  x_0, x_1, ..., with x_{j+1} = (3x_j + 1)/2^{v_j} (Syracuse form),
  e_p = sum_{j<p} v_j, R_p = 3^p/2^{e_p},
  P_p = prod_{j<p} (1 + 1/(3 x_j)), y_p = x_p/R_p, and
  V_j = #{p : x_p in [2^j, 2^{j+1})}. Then: (a) a positive T-orbit
  is unbounded iff x_k -> infinity, and every non-eventually-periodic
  positive orbit has pairwise distinct values. (b) MOD-3 LEMMA:
  x_j == (-1)^{v_{j-1}} (mod 3) for every j >= 1; hence at most one
  odd point of any positive orbit -- necessarily the first -- is
  divisible by 3, and any forward window not containing the first
  odd point has none. (c) FIVE-WAY EQUIVALENCE: for any positive
  orbit with pairwise distinct odd points (in particular any
  divergent orbit) the following are equivalent, with exact
  two-sided constants: (1) sum_j 1/x_j < inf; (2) P_inf < inf;
  (3) y_inf < inf; (4) sum_j 1/R_j < inf; (5) sum_j V_j/2^j < inf.
  The constants: 3 ln P_p <= sum_{j<p} 1/x_j <= (18/5) ln P_p (via
  t - t^2/2 >= (5/6) t at 0 <= t <= 1/3), y_p = x_0 P_p,
  sum_{j<p} 1/R_j = 3(y_p - x_0), and
  sum_j V_j 2^{-(j+1)} < sum_j 1/x_j <= sum_j V_j 2^{-j}.
  (e) DIV-CLOSE, self-contained form: on the T-clock write, for
  s_0 < k, N = k - s_0, O_k = #odd steps in [s_0, k), and call k
  W-tame iff 3^{O_k} <= 2^{N+W}. If sum_j 1/x_j < infinity on every
  divergent positive T-orbit, then every divergent orbit has, for
  every fixed W, only finitely many W-tame times k (tame values are
  distinct positive integers below x_{s_0} 2^W P_inf).
  Contrapositive: a divergent orbit with infinitely many W-tame
  times has sum_j 1/x_j = infinity and non-summable dyadic occupancy
  sum_j V_j/2^j = infinity. [map: T; odd points in Syracuse form;
  clause labels (a)-(e) skip (d) by convention of the source
  statement, whose (d) was cited context, not claim content]
status: proved
tier: 1
lean: Collatz.L325.claim
depends_on: []
created: 2026-07-23T22:55:00Z
updated: 2026-07-28T07:48:29Z
---

# g2_divergence/div/L325_divclose_equivalence_package

[[g2_divergence/div/_index|..]]

[[g2_divergence/div/L325_divclose_equivalence_package/_proof|_proof]]: Proof of
L325: pigeonhole for the divergence dichotomy, the two-line mod-3 congruence,
the renormalization identities and a pointwise rational inequality for the
five-way equivalence, and the window ledger for the self-contained DIV-CLOSE
form.

[[g2_divergence/div/L325_divclose_equivalence_package/doors/_index|doors/]]:
Program-level doors of the reciprocal-sum floor, carried here by
the five-way equivalence: the live spray/chain-pinning attack on
the sole surviving residual, the dormant recorded author-grade
chain-pin/entrance-band pass with its middle-band residual, and
the dormant face-internal contradiction route blocked on a
sweeper instrument.

[[g2_divergence/div/L325_divclose_equivalence_package/evidence/_index|evidence/]]:
Machine evidence for L325: exhaustive mod-3 congruence sweep, exact
renormalization identities (I1)/(I2) on four reference orbits, the pointwise
rational inequality behind the equivalence constants, the dyadic occupancy
bracket, and the W-tame window ledger. Exact integer/Fraction arithmetic; exit
0 = green.

***

**Significance.** This is the setup claim of the reciprocal-sum floor
program (DIV-CLOSE): the conjecture that every divergent positive
T-orbit has *finite* reciprocal sum over its odd points. The five-way
equivalence (c) converts that single target into five interchangeable
currencies -- product growth, renormalized value, clock ratios, and
dyadic occupancy -- and every later claim of the lane prices the floor
in whichever currency its mechanism reads. The dyadic form (5) is the
one the occupancy criterion
[[g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]]
localizes (consuming (1)<=>(5) and the capacity count), and the
run-mass reformulation
[[g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]]
(which consumes (1)<=>(5) as its pricing frame) rewrites (5) as a
statement about block runs. The mod-3 lemma (b) is the first
congruence layer: it powers the sieved packing cap
[[g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]] (which
consumes (b) for its sieve step) and the landing-parity rigidity of
L330(d).

**What this claim does NOT assert.** The floor itself is open -- this
claim is the reduction skeleton, not progress on the target. Clause
(e) proves floor => face-emptiness (no divergent orbit is cofinally
W-tame); the CONVERSE is unproved, and known dip profiles show why it
is not obvious (a divergent orbit could in principle bank an infinite
reciprocal sum through dips of size ~ p log p at odd-step time p while
never being W-tame). The two program targets -- the bare floor and the
tame-face kill -- are therefore NOT proved interchangeable; an attack
must pick one. Nothing here claims which occupancies orbits realize.

**Conventions.** Blocks are B_j = [2^j, 2^{j+1}); the map convention
(T with Syracuse odd-point clock) is named in the statement, and the
identities (I1) 2^{e_p} x_p = 3^p x_0 P_p and (I2) y_p = x_0 +
(1/3) sum_{j<p} 1/R_j are re-derived self-contained in
[_proof.md](_proof.md); (I1)/(I2) are the a = 3, b = 1 instance of the
general renormalized-value identity
[[spine_potential/L92_renormalized_value_identity/_index|L92]] (frame
agreement, not a dependency -- the proof here is self-contained).
The growth-cap context this statement deliberately omits (the old
clause (d)): an unconditional cap ln P_p <= 1/2 + (1/6) ln p on
divergent orbits is known separately -- the quantified drift floor
[[wall/drift/L63_quantified_drift_floor/_index|L63]] (ii) (tier 1; the
filed form is sharper, 1/2 + (1/6) ln k_p in the odd count
k_p <= p, on pairwise-distinct odd values as divergence supplies) --
so reciprocal sums grow at most logarithmically and the floor asks
bounded, not just log;
[[g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]] cuts
that log rate by a further 1/3.

**Program standing (the frontier).** The floor reduces along this lane to
run-mass convergence (the run-mass identity of
[[g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]]), and the
residual splits into a hover part (long dwells in one block) and a spray part
(entry counts across blocks). The hover residual is closed on distinct-values
orbits by the dwell-cap theorem
[[g2_divergence/div/L343_dwell_cap_theorem/_index|L343]]: per-run dwell <= 2
L*(j) - 1, which fires the hover-kill criterion of
[[g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]] (any cap
sequence with sum_j L*(j) D_j 2^{-j} finite). The SPRAY residual -- capping the
number R_j of block-j runs at a summable log-weighted shape, R_j = O(2^j/(j^2
(log j)^{1+eps})) suffices -- is the program's sole surviving obstruction, and
the live attack is the chain-pinning contraction question (the
[[g2_divergence/div/L325_divclose_equivalence_package/doors/spray_chain_pinning/_index|spray_chain_pinning]]
door). The dormant face-internal route is the
[[g2_divergence/div/L325_divclose_equivalence_package/doors/face_internal_contradiction/_index|face_internal_contradiction]]
door. The sibling crash-table lane
[[g2_divergence/div/L271_taut_crash_absorption/_index|L271]] attacks the same
face by basin absorption; its corridor_anchoring door and this claim's spray
door are complementary prices on the same enemy schedule, not duplicates.

**Unminted waypoints (consumption rule).** Three later waypoints of
the source lane -- the mid-band mass theorem (mass at dwell in
[aj, L*(j)) finite unconditionally, with the closing entry-count cap
R_j = O(2^j/(j^2 (log j)^{1+eps})) named exactly), the step-transfer
conservativity identity (every single-step-financed channel measure is
a two-sided constant-factor sub-sum of the reciprocal sum itself --
transport routes retired), and the launch/exit census (launch =
up-crossing equality, sharpened up-entry capacity, exit trichotomy,
and the return-gap pin 2^{E+1} > 3^g) -- deliberately carry no claim
ids: a registry decision of record judged that rows would duplicate
their home exposition. They are summarized here and restated
self-contained inside the sibling pages that consume them, at framing
grade only. BINDING CONSUMPTION RULE: any future filing that needs one
of these waypoints at proof-chain grade (load-bearing, not framing)
must first file it as its own claim with a freshly minted id; summary
citation stays legal only at framing grade.

**How to verify.** [_proof.md](_proof.md) is self-contained: pigeonhole
for (a), a two-line congruence for (b), the identities plus a
pointwise rational inequality for (c), and the window ledger for (e).
`evidence/main.py` machine-checks every load-bearing computation with
exact integer/Fraction arithmetic: the mod-3 identity exhaustively on
small odd seeds and along deep orbits, identities (I1)/(I2) and the
dyadic bracket exactly on four reference orbits, the pointwise
inequality t(1 - 3t) >= 0 exactly on a rational grid, and the window
tameness ledger on sampled windows. Exit 0 = green; runs in ~2 s
(~0.5 s with `--quick`).

**Area frame.** [[g2_divergence/_index|The g2_divergence chapter frames
L325 as the setup claim of its reciprocal-sum floor lane: the five-way
currency equivalence every later claim prices the floor in, plus the
first congruence layer]].

**Standing.** Proved. The argument
is elementary and fully re-derived here; the statement matches the
registry row of record for L325 (clause labels kept, including the
deliberate absence of a clause (d)).

The claim holds at tier 1: an independent fresh-context refutation campaign --
statement matched clause-for-clause to the row of record (the deliberate (d)
skip verified against the record's cited-context (d), the dyadic bracket's right
side checked against the canonical section); every load-bearing step re-derived
hostilely (the pigeonhole dichotomy, the mod-3 congruence via 2^{-1} == -1 (mod
3), the telescoping identities (I1)/(I2), the pointwise inequality
t(1-3t)/6 >= 0 on (0, 1/3], the block bracket, and the W-tame window ledger,
with the quantifier order of (e) checked per-orbit); both evidence modes green
with four external mutation probes convicting red and fast; the doors and the
unminted-waypoint consumption rider audited against the source lane (the three
waypoints named one-for-one, the old seam-audit flag on the L29(1) frame
discharged by the self-contained proof of (a)); and an original attack the filed
evidence never runs -- a certified log-bracket verification of the (c)(1)<=>(2)
constants, exact Fraction arithmetic with two-sided rational enclosures of e^q
on eleven distinct real orbits and six adversarial synthetic lists including the
boundary x = 1, with a negative control at constant 3.4 (below the true per-term
supremum 1/ln(4/3)) correctly refuted -- failed to refute the claim. The
campaign's harness is preserved verbatim as
[[g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/_index|verify]]
evidence.

## Roadmap

- [ ]
  [[g2_divergence/div/L325_divclose_equivalence_package/doors/spray_chain_pinning/_index|spray_chain_pinning]]
  (open): cap the block-run entry counts R_j at the summable log-weighted shape
  via chain pinning; the contraction question is the open core.
- [ ]
  [[g2_divergence/div/L325_divclose_equivalence_package/doors/chain_pin_entrance_band/_index|chain_pin_entrance_band]]
  (dormant): the executed chain-pin pass, residual = the middle-band wedge.
- [ ]
  [[g2_divergence/div/L325_divclose_equivalence_package/doors/face_internal_contradiction/_index|face_internal_contradiction]]
  (dormant): blocked on a proved sweeper pin no verified claim supplies.
- [ ] The floor itself and the tame-face kill remain open and NOT
  proved interchangeable -- an attack must pick one.

**Next:**
1. Attack the contraction question on
   [[g2_divergence/div/L325_divclose_equivalence_package/doors/spray_chain_pinning/_index|spray_chain_pinning]]:
   do joint entry-pair class counts grow strictly slower than the product of the
   single counts?
2. Resume
   [[g2_divergence/div/L325_divclose_equivalence_package/doors/chain_pin_entrance_band/_index|chain_pin_entrance_band]]
   at its recorded residual, the middle-band wedge.
3. Mint any consumed waypoint (mid-band mass, step-transfer
   conservativity, launch/exit census) as its own claim before any
   load-bearing use -- the binding consumption rule above.
4. Reopen
   [[g2_divergence/div/L325_divclose_equivalence_package/doors/face_internal_contradiction/_index|face_internal_contradiction]]
   only once a sweeper pin is proved as its own claim.
