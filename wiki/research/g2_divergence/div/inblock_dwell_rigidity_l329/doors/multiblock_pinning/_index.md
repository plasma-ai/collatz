---
name: research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/multiblock_pinning
desc: |
  Open door (reopened from a scope-bounded kill): extend the
  single-block word pinning of L329(c) to position-tracked
  multi-block (D-block) words. The original entropy kill (free
  valuation shift = positive entropy) was a one-paragraph judgment
  whose deciding quantity H(D) was never computed; for fixed-D
  two-sided position-tracked windows the reopening record argues
  H(D) < 1 strictly, and a certified H_ub(D) table (exact
  interval-IFS count + Fekete subadditivity) is the stated gate.
tags: []
sources: []
status: open
created: 2026-07-23T23:30:00Z
updated: 2026-10-07T20:41:54Z
---

# research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/multiblock_pinning

[[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/_index|..]]

***

**Status: open** (a reopened route: originally killed, the kill
reassessed as scope-bounded on review).

**The approach.** L329(c) pins entries per single-block word class.
The multi-block extension tracks a window of D consecutive blocks
with positions: a D-confined entry realizing >= E pin-bits of
composed word is counted by N_D(E) word classes, each one residue
class mod 2^E, giving #entries <= N_D(E)(2^{j-E} + 1). If the
position-tracked language's entropy H(D) = lim E^{-1} log2 N_D(E)
satisfies H(D) < 1, the count at E = j is exponentially below block
capacity -- a spray (entry-count) mechanism, the shape the run-mass
lane's spray residual demands (see the spray_chain_pinning program door on
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]],
which carries the run-chaining variant of the same hope). That residual
is an alternative route, not a requirement for the floor: L325's card
records the reciprocal-sum floor as supplied by
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0).

**The original kill and why it did not hold as written.** The route
was recorded dead as "free valuation shift = positive entropy:
counting recovers capacity only." On adversarial review the kill was
reassessed as SCOPE-BOUNDED: it was a one-paragraph entropy observation
with zero driver coverage, and the quantity its verdict turns on --
H(D) for the position-tracked two-sided language -- was never
computed. The reopening record argues that H(D) < 1 strictly for every
fixed D (the no-11-type run-pattern exclusion moves the composition
singularity off the critical point) -- an author-recorded argument, not
a filed claim, which the gate below is to certify -- while the kill IS correct for the one-sided
confined-below-2^J language (H = 1 there) and for
unique-representative dwell-cap consumption -- those deaths stand.

**The stated gate (pre-registered, from the source's reopening
record).** (1) An exact interval-IFS word-count driver for the
position-tracked D-block confined language (exact rational
endpoints, the circle machinery of the lane generalized from
D = 1), with a BLIND reimplementation; Fekete subadditivity turns
any finite-depth exact count into a certified upper bound H_ub(D),
D = 1..8, no extrapolation. Control legs: N_1(m) = m + 1 must
reproduce the single-block census; the no-11/no-222 exclusions at
D = 1; the unconstrained count 2^{E-1} recovered as the confinement
is removed. (2) Only then the assembly probe, with the anticipated
failure mode stated: an entry escaping its D-window in O(1) steps
accrues only O(D) pin bits, and since 1 - H(D) decays like 2^{-cD},
catching sprawlers by growing D explodes the confinement threshold.
Success criterion: entry counts R_j = O(2^j/(j^2 (log j)^{1+eps})).

**Binding guard (carried from the source record).** No
valuation-forcing or corridor plank from other lanes enters any
count on this route without a normalization audit in the style of
L329's own L320 guard (see [_proof.md](../../../../../../theory/g2_divergence/div/L329_inblock_dwell_rigidity/_proof.md), final
remark): the L320 lesson is that a plank proved in the full-T-orbit
normalization need not transfer to the odd-points-only one, or the
reverse.

**Honesty notes.** Two of the residue rigidities the reopening names
(drop parity, arrival slots -- see
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](d)
for the first) are word-implied and cut nothing extra; the operative
cut is the position confinement, and the exact count is the actual
demand. Strategic success was assessed at well under 50%; the
H_ub(D) table is useful whatever the verdict (it prices
every future multi-block counting proposal).
