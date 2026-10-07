---
name: research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/corridor_injectivity_plank
desc: |
  Open door: the corridor-injectivity plank (Lemma U) -- same-word
  points of a block with letter sum E >= j coincide (Terras
  pinning + block width), so per-gap window counts equal realized
  corridor-word counts and any certified occupancy exponent below
  1 drops the corridor channel from the spray residual list.
  Census legs found zero same-word long-gap pairs at every tested
  scale, both signs; measured width-ladder exponents ~0.876.
  Checked sound twice in the earlier record, never proved out.
tags: []
sources: []
status: open
created: 2026-07-24T04:20:00Z
updated: 2026-10-07T21:06:06Z
---

# research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/corridor_injectivity_plank

[[research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/_index|..]]

***

**Status: open** (twice independently vetted as sound in the
earlier record's adversarial checking layer; never executed to a
proof; no theorem record exists in this repository for it).

**The idea (Lemma U).** For odd points of B_j carrying the same
internal word with letter sum E >= j, the exact-word residue
pinning of this claim's calculus (same-word odd points share one
class mod 2^{E+1}, the class of L338's Lemma R; the Lemma T
congruence of L329(c) gives mod 2^E) meets the block width 2^j:
one residue class of modulus above the block width contains at
most one block point, so
same-word points COINCIDE. Consequence: the per-gap window count
A_j(g) — same-block first-return windows of gap g — EQUALS the
number of realized corridor words, converting corridor occupancy
from a point count into a word count that the complexity
machinery of
[[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348]] and
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]]
can price.

**The closure criterion.** If A_j := sum_g A_j(g) <=
C 2^{(1-delta) j} for ANY delta > 0, then sum_j j A_j 2^{-j}
converges and the corridor channel drops out of the spray residual
list — any exponent strictly below 1 suffices, polynomial savings
are not needed. This is the plank's whole demand: a certified
sub-capacity bound on realized corridor words.

**What stands (recorded census data, exact scanned ranges,
never coverage beyond them).** Exhaustive per-block first-return
censuses in the earlier record found ZERO same-word long-gap
window pairs at every tested scale — the plus map through
j = 26 (over 1.6 million long-gap windows at the deep end) and
the twin control through j = 20 — with the pin arithmetic
E >= j + 1 holding at every long-gap window, no violations, both
signs. Measured width-ladder occupancy exponents rise from ~0.43
at width 2 toward saturation at ~0.876 for widths >= 8 — strictly
below capacity — but all exponents are finite-range fits with no
certified limits, and at these depths the corridor floor is
vacuous, so the fixed-width ladder is only the honest asymptotic
surrogate.

**Why this door and not a claim.** Lemma U itself is a half-page
of pinning arithmetic away from a filed proof, and the source
program's checking layer twice judged the composition sound
(independently proposed and vetted twice), but no execution pass
ever wrote the proof or certified any occupancy exponent — the
content is a vetted plan with census legs, exactly door-grade.

**Kill/revival shape.** The plank's first half (Lemma U + the count identity) is
elementary and low-risk: proving it either succeeds cheaply or exposes a
pin-modulus defect worth recording on this claim. The second half (a certified
occupancy exponent below 1) is the real question; it inherits the per-block
ceiling of
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]](c) —
per-block counting alone cannot produce the summable bound, so the certification
must be corridor-global (the cross-block extension named at L348's
[[research/g2_divergence/div/run_count_law_kernel_l348/doors/cross_block_complexity/_index|cross_block_complexity]]
door is the natural engine). A certified exponent >= 1, or a proof that realized
corridor words track capacity, walls the door.
