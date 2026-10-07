---
name: research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning
desc: |
  The live program door: cap the block-run entry counts R_j at the
  summable log-weighted shape (R_j = O(2^j/(j^2 (log j)^(1+eps)))
  suffices) via chain pinning -- consecutive j-runs of one orbit are
  deterministically chained, a two-run joint pin is already priced
  by the return-gap pin 2^(E+1) > 3^g, and the OPEN contraction
  question is whether joint entry-pair class counts grow strictly
  slower than the product of the single counts.
tags: []
sources: []
status: open
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T22:12:08Z
---

# research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning

[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/_index|..]]

***

**Target.** The SPRAY residual -- the sole surviving obstruction of
the reciprocal-sum floor program. In the run reformulation (the run-mass
identity of sibling claim
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]]),
the floor is equivalent to run-mass convergence; with the
hover residual closed on distinct-values orbits by the dwell-cap
theorem [[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]],
what remains is a cap on the NUMBER R_j of block-j runs. Sufficient shape:
R_j = O(2^j/(j^2 (log j)^{1+eps})) -- a log-weighted summable density,
strictly below the block-capacity order 2^j that counting arguments
deliver.

**The mechanism this door names.** Consecutive j-runs of one orbit
are deterministically chained: the entry of run n+1 is a function of
the entry of run n. A two-run joint pin is already priced -- it is
the return-gap pin 2^{E+1} > 3^g at gap g = dwell + inter-block steps
(filed as the PIN clause
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]](i),
tier 0, with the word rigidity of L341(ii)), giving entry_n determined
mod 2^E with E >= floor(g log2 3).
The OPEN question, never computed: does the joint class count of
consecutive entry pairs (e_n, e_{n+1}) grow strictly SLOWER than the
product of the single-entry counts -- a per-chain-step contraction? If
chains of length c contract by a factor rho < 1 per step, entry counts
drop below capacity by rho^c and the closing cap comes into reach.

**Why the naive versions die (walling context, cited).** Any pure
counting/packing execution of this door re-enters the structural
ceiling (sibling claim
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]],
whose structural localization proves packing at any modulus caps
density at a constant, never summable -- its return_word_counting
door records the counting execution of this idea and its wall), and
single-step weight transport is exactly
conservative (the step-transfer identity of the source lane's
conservativity waypoint): the door survives ONLY as a multi-step
coherent-pinning mechanism with a genuine contraction. Check the
contraction question FIRST -- it is cheap, and an exactly
multiplicative pair count kills the door back into the counting
ceiling.

**Recorded frontier (qualified live map).** Three results stand as
separate open rows, quoted with no proof in this tree and consumed only as
quoted: the
corridor middle-band wedge kill
[[theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/_index|L537]],
the far-band window cap
[[theory/g2_divergence/div/L538_far_band_window_cap/_index|L538]], and the
chain-suffix visit cap
[[theory/g2_divergence/L539_chain_suffix_visit_cap/_index|L539]]. No outside
standing transfers to them. Two companion observations named below have
no card here and stand author-recorded only. The L537 wedge kill,
an open row with no proof in this tree, would cap lifetime corridor down-window counts at
2^{0.94996 j + O(log j)} <= 2^j/j^4 for every j >= 2311, reducing the
spray residual to the far band alone; the open row L538 records a far-band cap of shape ~2^{0.9502 j}
(an author-recorded companion observation, uncarded here, has the supply
deficit exponential rather than polynomial -- the cap is near-sharp); the
open row L539 records the chain-suffix
visit-cap that RAN this door's probe with the smallest import cone in the program (the
run-mass identity of L330 plus a single corollary of the sibling
claim
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]],
its clause (vi)), closing the short-gap
spray channel at 2^{0.9501 j + o(j)} while proving the O(j)-strength
cross-run counting transplant impossible (any contraction won here
is necessarily weaker than the in-run law); and an author-recorded
same-word cap (uncarded here) killing the pattern-locked
zero-switching-entropy stratum
pointwise and j-free, leaving the switching entropy of the
window-word stream as that route's named residual. Composed, these
make the spray kill candidate-complete at recorded standing --
the surviving demand on this door is the COMPOSITION of the two band
caps into a minted entry-count cap (see the both-bands quantifier on
L330's capacity_composition_lp door) and the contraction question
below, which none of the recorded rows answers.

**Starting material.** Lemma T (Terras pinning, restated as the forced-word
rigidity of sibling claim
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]](c)); the
return-gap pin, filed with the window census as sibling claim
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]] (i); and a first
executed pass on the contraction question and the corridor entrance band,
carried at author-recorded standing with its caveats on the sibling door
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/chain_pin_entrance_band/_index|chain_pin_entrance_band]]
-- consult it before fresh work here. The sibling crash-table door
[[research/g2_divergence/div/taut_crash_absorption_l271/doors/corridor_anchoring/_index|corridor_anchoring]]
prices the same enemy schedule from the basin side; a contraction won here would
sharpen its anchoring demand, not duplicate it.
