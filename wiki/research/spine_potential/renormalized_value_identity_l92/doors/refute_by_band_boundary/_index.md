---
name: research/spine_potential/renormalized_value_identity_l92/doors/refute_by_band_boundary
desc: |
  Walled door: refute L92 by hunting band-boundary or
  equality-case failures of the pinch. Cannot work -- (i)/(i') are
  exact identities and (ii) is a product of interval memberships.
tags: []
sources: []
status: walled
created: 2026-07-23T12:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/renormalized_value_identity_l92/doors/refute_by_band_boundary

[[research/spine_potential/renormalized_value_identity_l92/doors/_index|..]]

***

Walled by the claim's own proof -- the brick is a theorem.

**The approach.** Attack the pinch (ii) at its boundary: sweep marginal
prefixes at integer levels W and at real-parameter bands (6^{1/2} and
similar, compared by exact cross-multiplication of powers) hunting for a
prefix where the two-sided bound fails, or for an equality case revealing
a strict-vs-weak inequality slip; attack the two consequence sentences
separately (an orbit marginal forever might diverge super- or
sub-linearly; a cycle might sit in a band exactly).

**Why it cannot work.** (i) and (i') are exact identities, verified as
such at every prefix of every probed orbit (including both cousin maps --
map-genericity is part of the claim); there is no error term to
accumulate. (ii) is a product of interval memberships -- band inversion,
summation, one multiplication -- with no rounding anywhere, so there is
no boundary to break: any counterexample to (ii) would have to violate an
interval membership its own hypothesis asserts. The consequence sentences
add nothing attackable: marginal-forever divergence is (ii)'s lower bound
read along p -> infinity with the upper bound capping the rate, and the
banded-cycle escape is the parity fact a^P odd, 2^sigma even (see
[_proof.md](../../../../../theory/spine_potential/L92_renormalized_value_identity/_proof.md)). A sweep of several hundred marginal prefixes
over high-excursion orbits at integer and real band levels
(`evidence/main.py`, the level-W sweep leg) finds the pinch tight and
exceptionless; the mutation legs confirm the same sweep detects a false
coefficient and a false bound, so its silence is meaningful.

**What would reopen it.** Nothing at this statement: a refutation would
contradict one-block algebra. A sharper target is the strengthened constants
under the all-window hypothesis -- see the
[[research/spine_potential/renormalized_value_identity_l92/doors/all_window_sharpening/_index|all_window_sharpening]]
door.
