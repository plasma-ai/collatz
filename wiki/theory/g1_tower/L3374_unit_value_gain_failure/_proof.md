---
name: theory/g1_tower/L3374_unit_value_gain_failure/_proof
desc: "An exact pd positive-integer counterexample to local primitive unit-value gain, with fresh effective precision."
tags: []
sources: []
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:30:00Z
---

# theory/g1_tower/L3374_unit_value_gain_failure/_proof

***

## Complete minimum and witness

[[theory/g1_tower/L3372_causal_primitive_transport/_index|L3372 gives the complete odd-slope unit-value optimizer and the surviving cumulative transport bound]].
On each nonsingular triple, write its lift as u*z_root+2^E*z_intercept.
Its coefficient one-norm is convex piecewise linear in u. Testing the two
odd integers adjacent to every coordinate kink gives its minimum over odd
u. [[theory/g1_tower/L3370_mixed_window_optimizer/_index|L3370 makes the minimum over every triple the complete full-window image minimum]].

Start the actual shortcut orbit at x_0=1179740239, so Y=1179740240.
The old anchor has index 9, time 35 and depth 3; its next anchor has time
39 and depth 4, with clearance 3*4-2*(39-35-3)=10. Completing that
witness's block reaches anchor index 11 at time 44 with depth 1.

The full-window minimum before and after completion is as follows.

| Quantity | Old window, indices 0 through 9 | Completed window, indices 0 through 11 |
| --- | --- | --- |
| Causal E | 38 | 45 |
| Primitive image (u,v) | (233,-1568976) | (29823,978911312) |
| Complete minimum D | 13528687/617 | 11353665727242820113/2861940681071 |
| Paid ratio r | 26559826857/2499438451937 | 269432193330333326883717/35839484580461927067054143 |

The quotient of the two ratios is

    15644145908338960986376560549/22112961986145009000372406231 < 1.

Both images have gcd one and Yu+v exactly 2^E. Clearing the actual rational
polynomial multiplies the entire endpoint gcd by precisely the clearing
denominator, so their effective precisions are genuinely 38 and 45.
The new D is larger than 128 times the old D. Thus the failure remains
after charging the source-price change; it is not only price growth.

The two full continuous widths coincide, at
5683385980615131136/4846187115. Scaling the old slope 233 by 128 yields
the forbidden even slope 29824. The adjacent permitted odd slopes force
a nonzero root-line displacement and a large intercept change. The
continuous relaxation does not capture this arithmetic grid effect.

## Exact finite verification

The retained checker rebuilds the actual word, full source and all anchor
coordinates from the seed, rather than reading a search result. It checks
the independently certified full-prefix residues through times 38 and 45.
It minimizes on all 120 old and 220 new triples, discarding singular ones,
using Fraction arithmetic and the complete kink rule. A second implementation
over FLINT rationals agrees with both minima. The displayed costs and
images are explicitly pinned; all comparisons use exact arithmetic.

The full orbit is replayed to a repeated state, with exhaustion of the
finite guard an error. Every future anchor score is at most the old score.
Inside each odd run the score decreases by five per step, and the following
even gap has score below its preceding anchor. Hence the old anchor is pd
for the entire convergent orbit, not only the sampled prefix.

These are author checks, not an independent review. The example uses one
compatible positive integer bank throughout. It contains no actual H1
orbit and says nothing about an eventual bank-dependent H1 selection.
The optimizer and cumulative algebra transport to signed-three and five;
this particular finite failure is a positive-three input. The summable
inverse-quality error in L3372 survives and explicitly pays this loss.


## Verification standing

This is an author-recorded argument. The exact finite checks test the
specified identities and witnesses; the universal deductions are the
written proof. No independent review or unexamined external theorem
is used as a warrant. The evidence page gives the reproducible scope.
