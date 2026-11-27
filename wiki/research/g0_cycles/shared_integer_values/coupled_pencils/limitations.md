---
name: research/g0_cycles/shared_integer_values/coupled_pencils/limitations
desc: >-
  A primitive minimum-66 literal source defeats general three- and four-state exact content while its intersected certificate remains one.
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T23:07:57Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/limitations

This refutes [[theory/g0_cycles/L2525_four_state_pencil_exact_content/_index|L2525]], using the [[research/g0_cycles/shared_integer_values/coupled_pencils/pencils|prime common-root criterion]].

## Exact-content counterexample

Before building a global sketch on equality with g, a deterministic
constructor tested it outside the lane family. The normalized word

    (2,3,1,1,1,2,2,1,3,2,1,1,1,2,1,2,1)

has K=17, E=27, D=5077565, N_0=1460071501, g=1 and minimum
336034931/D>66. Its entry and h_0,h_1,h_2,h_3 all vanish at X=-3
modulo five, as does the upper anchor. Therefore five divides both
the three-state and four-state pencil contents, although five does
not divide g. The next observation h_4 is one at this root modulo
five. `evidence/util/global_shadow_search.py` records the complete source and
states; it found this witness after 581 deterministic draws, 475
eligible sources. The counts have no asymptotic interpretation.

This refutes unrestricted exact-content equality for three or four
upper observations, even when the entry is added to the pencil.
It does not refute a strict bound below D. In this particular example
C_2=1, so intersection with the neutral observations already removes
the surplus; no failure of Jhat_3 is claimed.

Post-mortem: a fixed number of common-root observations does not
identify true content on arbitrary literal sources. The successful
family proof used the actual two-boundary carry, elimination of its
second lane, and the resulting finite exceptional-prime list. It
cannot be exported by dropping that construction. Conversely, this
17-state witness does not refute a strict joint-certificate bound or
an adaptive number of coupled observations.

## Consequence for the whole argument

The remaining input is the strict D-part estimate in
[[theory/g0_cycles/L2526_strict_coupled_pencil_supplier/_index|L2526]],
or an adaptive extension with a proved finite stopping bound. Its precise
gap is a bound on simultaneous residue roots and their full powers for
arbitrary actual carry corrections, while retaining the literal unit and
source height. The fixed-family elimination supplies such a bound only
on its stated family. An exact-content identity for these fixed stabilized
observations on all words is false and cannot substitute for this estimate.
In contrast, [[theory/g0_cycles/L2529_adjacent_firing_exact_content/_index|L2529]]
recovers exactly g from different observations: one actual firing and
two consecutive anchors. That identity still requires a separate
literal-unit estimate to make g<D.

The alternative literal smaller recurrent component remains open at its
full-support, integer-preserving supplier. Neither the counterexample
here nor distinct-root shadows settle that alternative. The
[[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole sketch]]
retains the two gaps separately.
