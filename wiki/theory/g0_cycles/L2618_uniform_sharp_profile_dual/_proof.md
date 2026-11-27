---
name: theory/g0_cycles/L2618_uniform_sharp_profile_dual/_proof
desc: Open uniform capacity certificate supplier for the summable-error unit weight on ordered profile graphs.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2618_uniform_sharp_profile_dual/_proof

***

## Definitions and sufficient whole-target sketch

[[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614 supplies the graph, eligible sizes, filters and dual identity]].
[[theory/g0_cycles/L2617_summable_unit_weight/_index|L2617 supplies the rational sharp weight and source implication]].
Use the same sorted least-label test; replace w by w_sharp in the cost
test and in the dual charges. The assertion deliberately permits either
filter or the full-incidence certificate: it does not assert a dual bound
for components already rejected by a filter.

1. Take one hypothetical nontrivial ordinary connected source. Its minimum
   is at least seven. Its integer rank excesses a are nonnegative.
2. Choose a dyadic d with S=sum(a)<2d. The ordered common profile is
   literally H=Y. Its K distinct values satisfy the graph conditions,
   Hmax=2K+1+2S<=2K+4d-1 and K<=4d-5; the latter follows by
   packing odd nonmultiples of three from minimum at least seven.
3. Its sharp cycle cost is negative. Both sorted-vertex filters are
   necessary conditions and therefore accept it.
4. **Open link:** produce the asserted full-incidence certificate for its
   maximum, or prove a stronger exclusion retaining the actual unit source.
5. The dual would give K<=U<Kmin<=K, a contradiction.

Steps 1,2,3 and the conditional implication in 5 are proved. Step 4 is
not. This supplier is sufficient for the whole target; no strictly weaker
keystone classification or independent referee ruling is claimed.

## What is known and what remains

The finite certificates cover dyadic d<=2048, including zero tails.
Prefix capacity supplies the outer maxima asymptotically, with explicit
L>=(101/25)d exclusion for d>=2^383. Summable-error separation excludes
every simple cycle with nonnegative carries and a positive carry.
These results do not exclude native zero-carry cycles. Mixed-sign
cycles could also refute this unconstrained graph supplier without
refuting the source-conditioned target. The exact coarse 70-cycle
counterexample is rejected by the sharp weight, so it is not such a refutation.

The next construction test is a source-conditioned certificate at the
remaining maxima near or below 4d, using the sharp cost and prefix capacity.
A mixed-carry counterexample would instead require restoring the omitted
rank-floor coupling. Both routes must retain the same integer in both
incidences. Residue-only reduction to the preceding dyadic graph fails:
the edge 43->65 at d=8 reduces to 43->17 modulo 48 and violates the
exponent-one rise condition. Merely telescoping vertex logarithms leaves
the native cycle problem unchanged.
