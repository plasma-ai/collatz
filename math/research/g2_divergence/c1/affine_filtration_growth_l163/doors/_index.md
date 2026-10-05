---
name: research/g2_divergence/c1/affine_filtration_growth_l163/doors
desc: |
  Doors of L163: the open g_induction (the g -> g+1 filtration
  induction, all g), substitution_presentation (self-similar
  presentation via the L163(a) substitution, kill-first stability
  test), all_even_k_uniformity (margins never obstruct the K-even
  witness family), and census_constancy (the D2-collision census as
  the sharpest kill-or-confirm numerical target).
tags: []
sources: []
created: 2026-07-23T21:04:26Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/c1/affine_filtration_growth_l163/doors

[[research/g2_divergence/c1/affine_filtration_growth_l163/_index|..]]

[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/all_even_k_uniformity/_index|all_even_k_uniformity/]]: Open door: all-even-K uniformity of the L163(c) witness family --
prove the sigma_1 margins never obstruct, so the exact-equality
pair (N1 = 17 2^(K-1), N1 - 3) is a (b)-witness at EVERY even K.
The head branches are uniform already; the window-tail branches
need the accumulation machinery of L152's separation section.

[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/census_constancy/_index|census_constancy/]]: Open door: census constancy -- the measured D2-collision census
(five sigma_1 states carrying six collision events in the swept
boxes) is constant in every measured range and conjectured
constant; the sharpest single kill-or-confirm numerical target the
exact-cover program leaves. Includes the second-implementation
and D2-grading-projection attack recipes.

[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/g_induction/_index|g_induction/]]: Open door: the g -> g+1 filtration induction for every g. L163 is
the g = 1 -> 2 case; the (a)-identity supplies the generation-g+1
cut family from the generation-g family; what is missing is the
witness step at general g -- for every g, a pair equal on Phi_g
and different at generation g+1.

[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/substitution_presentation/_index|substitution_presentation/]]: Open door: the self-similar presentation of the affine filtration.
Candidate substitution S (p 2^i -> p 2^(i+m), 3^b -> 3^(b+1),
c 2^j -> 3c 2^j, adjoin p 2^i) from L163(a); the build is the
exact equality cuts(g+1) = S(cuts(g)) -- no cut missing, none
extra -- with a kill-first transition-stability test per rung.

***

Four doors, none load-bearing for the claim: g_induction is the
general-g successor of the proved g = 1 -> 2 step, and the other
three are the attack shapes the exact-cover program left aimed at it
(the substitution presentation with its kill-first stability test,
the all-even-K uniformity of the exact-equality witness family, and
the D2-collision census as the sharpest numerical target).
