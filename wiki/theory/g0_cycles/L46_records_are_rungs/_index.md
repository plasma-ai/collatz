---
name: theory/g0_cycles/L46_records_are_rungs
desc: |
  L46 (records are rungs): the record set of the log2(3) near-miss
  margin delta(k) is exactly the above-side convergent/semiconvergent
  ladder, by exact in-block additivity; rung-certified thresholds
  propagate to every k. Conditional on H(V) (V = 2^68 or 2^71): no
  nontrivial positive T-cycle with fewer than 72,057,431,991 odd
  steps; charter-map length >= 186,265,759,595. Proved; maps:
  shortcut T, charter C length stated.
tags: []
sources: []
id: L46
statement: |
  Let theta := log2(3) and, for k >= 1, let the margin be
  delta(k) := ceil(k theta) - k theta = n_min(k) - k theta, where
  n_min(k) := min{n : 2^n > 3^k}. Let the ladder (the record rungs)
  be the above-side convergent/semiconvergent denominators of theta:
  r = q_j + t q_{j+1} for odd j and 0 <= t <= a_{j+2} - 1, where
  a_i, p_i/q_i are the continued-fraction terms and convergents of
  theta. Unconditionally: (T5) the record set of delta -- the k with
  delta(k) < delta(k') for all 1 <= k' < k -- is EXACTLY the ladder,
  with record values |e_j| - t e_{j+1} (e_i := q_i theta - p_i)
  strictly decreasing along it; the mechanism is exact block
  additivity, delta(r + b) = delta(r) + delta(b) for every rung r at
  level j and every 0 < b < q_{j+1} (in-block the fractional-part
  sum always wraps past 1, and additivity holds exactly ON the wrap;
  the additivity-breaking no-wrap case is empty in-block), plus the
  below-side one-sided approximation lemma. (T6) For any rational
  eps > 0: if delta(r) > r eps at every ladder rung r < R, then
  delta(k) > k eps for every integer 1 <= k < R. (T7, conditional on
  H(V) for V in {2^68, 2^71} -- every positive integer <= V
  converges to 1 under the shortcut map T): no nontrivial positive
  integer T-cycle has odd-step count k < R* := 72,057,431,991
  (= q_21 + q_22; the 43 ladder rungs below R* are certified dead at
  both floors in exact rational arithmetic, and R* is the first rung
  that genuinely survives the test); hence any nontrivial positive
  integer T-cycle has total T-steps n >= n_min(R*) = 114,208,327,604
  and charter-map (C) length n + k >= 186,265,759,595.
  [maps: shortcut T; charter C length stated]
status: proved
tier: 0
depends_on: [L6]
created: 2026-07-23T16:30:00Z
updated: 2026-12-04T05:14:11Z
---

# theory/g0_cycles/L46_records_are_rungs

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L46_records_are_rungs/_proof|_proof]]: Proof of L46: four continued-fraction lemmas (below-side one-sided
approximation, below-side minimum, margin at rungs, exact block
additivity), then T5 records-are-rungs, T6 threshold propagation,
and T7, the conditional cycle-length floor under H(V).

[[theory/g0_cycles/L46_records_are_rungs/evidence/_index|evidence/]]: Machine evidence for L46: the continued fraction of log2(3)
re-derived from a certified 2^-700 enclosure (terms decided, never
rounded, sides cross-checked by exact integer power comparison
for j <= 15 full / j <= 9 quick),
records == rungs and block-additivity exhaustive sweeps, and the
43-rung dead certificate at both floors with the frontier rung R*
certified live. Exit 0 = green; ~0.1 s quick, ~6 s full.

[[theory/g0_cycles/L46_records_are_rungs/silent_block|silent_block]]: Supporting page for L46: the additive decomposition
delta(R* + b) = delta(R*) + delta(b) holds for every
1 <= b < q_22 -- the whole silent block (R*, q_23) -- with the
wrap exception certified empty (the below-side minimum
|e_21| + e_22 strictly exceeds delta(R*) = |e_21| - e_22). So the
block's margins are rung data below R* shifted by delta(R*); at
the 2^71 floor only R* is live in [R*, q_23), and a floor of
2^75 - 1 would kill R* too.

***

**Significance.** This claim is the exact, ladder-form cycle-length
lower bound for the cycle question G0, and the home of this cluster's
rung vocabulary. A nontrivial positive integer T-cycle with k odd
steps and n total steps forces n - k theta to be small (the pinch of
[[theory/g0_cycles/L6_cycle_algebra_package/_index|L6's cycle algebra
package]]), while n >= n_min(k) always; so the
margin delta(k) measures how far the count k is from hosting a cycle.
The theorem turns a FINITE exact-rational computation -- 43 rungs --
into a statement about every k below R*: the records of delta are
exactly the ladder rungs (T5), and per-rung threshold clearance
propagates to all intermediate k by exact block additivity (T6), by
proof rather than extrapolation. Under the verified-convergence floor
H(V) this yields the certified bound of T7.

**Vocabulary (used across this cluster).** The *margin* delta(k), the
*ladder* of *record rungs* r = q_j + t q_{j+1} (odd j -- the
above-side convergents and semiconvergents of log2(3)), and the rung's
companion numerator n_min(r) = p_j + t p_{j+1} are as in the
statement. A rung is written (n, k) when its companion numerator
matters, e.g. (485, 306). The *rung word* -- the characteristic
Sturmian parity word attached to a rung and its rational cycle -- is
the subject of
[[theory/g0_cycles/L86_rung_word_octave_law/_index|L86]], the rung-word
octave law, which consumes this
ladder. The first rungs are k = 1, 3, 5, 17, 29, 41, 94, 147, 200,
253, 306, 971, ...

**How the conditional enters.** H(V) is the hypothesis that every
positive integer <= V converges to 1 under T. It is consumed only in
T7, through the dead test of L6: a nontrivial cycle's minimal element
exceeds V, so n - k theta < k log2(1 + 1/(3V)), and a count k is dead
whenever delta(k) >= k log2(1 + 1/(3V)).
[[../library/barina_2020_convergence_verification/historical_verification_scope|Barina's historical Section 5 report]]
covers positive starts strictly below 2^68. Its statement and definitions are
claims checked; the computation is not independently audited. The source
uses descent below a start as its stopping criterion and reports convergence
for the finite range. H(2^68) additionally includes the endpoint, so its use
requires a separate endpoint-convergence justification and an explicit
identification of the source and consumer map conventions. The extraction
supplies no endpoint bridge. The 2^71 choice retains its separate Barina 2025
attribution, outside the historical extraction's coverage. Both H(V) choices
remain named hypotheses here. Nothing upgrades the floors' status: T5 and T6
are unconditional continued-fraction combinatorics; T7 remains conditional.

**How to verify.** Run `evidence/main.py` (well under a second in
`--quick`, ~6 s full). It re-derives the continued fraction of log2(3)
from a certified 2^-700 enclosure with every term decided by interval
arithmetic that cannot silently round (and cross-checks convergent
sides by exact 2^p-vs-3^q integer power comparison for j <= 15 full,
j <= 9 quick); checks
records == ladder and the block-additivity integer identity
n_min(r + b) = n_min(r) + n_min(b) by exhaustive sweep; and certifies
the 43-rung dead certificate at both floors together with the exact
values of R*, n_min(R*), and the charter-map length floor; a final
section certifies the silent-block facts of
[[theory/g0_cycles/L46_records_are_rungs/silent_block|silent_block]]
(additivity over R* on sampled offsets, the empty wrap exception,
the block frontier at 2^71, and the 2^75 - 1 floor-raise price;
the minimal killing floor ~2^71.88 display is recorded on
silent_block, outside the evidence run). The
proof in [_proof.md](_proof.md) is elementary and self-contained given
the standard continued-fraction facts it names.

**Standing.** Proved; the proof is pinch-only and sharp for what the pinch
gives: the frontier rung R* itself genuinely survives the dead test at both
floors (its margin interval sits strictly below its threshold), so killing R*
requires input beyond the product-form pinch -- residue-class machinery of the
Hercher kind (L119, the Hercher ladder stall, and L183, the Hercher Thm 21'
repair, hold that frontier). Beyond the pinch's own frontier, the additivity
mechanism continues exactly onto the silent block (R*, q_23) -- see
[[theory/g0_cycles/L46_records_are_rungs/silent_block|silent_block]]: only R*
itself is live there at the 2^71 floor, and a floor raise to 2^75 - 1 would
retire the whole block. The bound is the ladder-exact form of the classical
Eliahou-style cycle-length bounds, independently derived and certificate-backed.
The record values and the additivity identity are exact; no statement here
depends on floating-point computation. Author-recorded (tier 0): no independent
verification record (paths, date, scope, verdict) is retained under
`evidence/verify/`; the standing rests on the proof and evidence named here.

**Literature.**
[[../library/barina_2020_convergence_verification/historical_verification_scope|The historical extraction records the strict range and descent semantics]]
of Barina's unnumbered Section 5 statement, with claims-checked coverage only.
It leaves the endpoint bridge to H(2^68) unresolved and does not supply the
later 2^71 floor, whose separate Barina 2025 attribution is retained.
Both floors are consumed as named hypotheses only. The
Eliahou-style comparison is consistency-only:
[[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|the shelf's Halbeisen-Hungerbuhler
card records the classical cycle-length-bound neighborhood]], while
the ladder-exact bound here is independently derived and no source is
on the proof path.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the rung stratum's anchor: the record set of the margin IS
the ladder, and rung-certified thresholds propagate to every k --
the vocabulary the counting stratum runs on]].

## Roadmap

- [x] T5 (records are rungs) and T6 (threshold propagation) proved
  unconditionally by exact block additivity; T7's conditional cycle-length floor
  certified at both published floors (43 rungs dead, R* genuinely live).
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date, verdict) and
  a distinct grader's grade retained under `evidence/verify/`.
- [x] The silent block (R*, q_23) settled on
  [[theory/g0_cycles/L46_records_are_rungs/silent_block|silent_block]]:
  additivity continues exactly over R*, only R* is live there at
  the 2^71 floor, and the floor-raise pricing is recorded (minimal
  killing floor ~2^71.88 display; 2^75 - 1 the landmark line).
- [ ] Killing R* itself -- beyond the product-form pinch by proof;
  needs residue-class machinery of the Hercher kind (L119/L183 hold
  that frontier) or the floor raise priced on silent_block.
- [ ] The endpoint of H(2^68). "How the conditional enters" asks for
  the convergence of the endpoint and for an identification of the
  source's conventions with T. Both are on file:
  [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9 (tier 1) states that descent below each start gives convergence for every n < 2^68 by strong induction and that 2^68, a power of two, reaches 1 by 68 halvings, and proves in its clause (0) that a start reaches 1 under the charter map exactly when it does under T]].
  Citing L9 in that paragraph would leave H(2^68) resting on the
  reported computation alone; it stays a named hypothesis here.

**Next:**

1. The floor raise: at 2^75 - 1 the whole silent block retires,
   R* included -- the price certified on silent_block.
2. Residue-class input at the frontier rung -- the pinch is sharp,
   so any in-mechanism improvement is provably unavailable; work
   lands on the L119/L183 side, not here.
