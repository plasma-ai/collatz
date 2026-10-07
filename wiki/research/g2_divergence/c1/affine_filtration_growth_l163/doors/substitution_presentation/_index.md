---
name: research/g2_divergence/c1/affine_filtration_growth_l163/doors/substitution_presentation
desc: |
  Open door: the self-similar presentation of the affine filtration.
  Candidate substitution S (p 2^i -> p 2^(i+m), 3^b -> 3^(b+1),
  c 2^j -> 3c 2^j, adjoin p 2^i) from L163(a); the build is the
  exact equality cuts(g+1) = S(cuts(g)) -- no cut missing, none
  extra -- with a kill-first transition-stability test per rung.
tags: []
sources: []
status: open
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T21:02:42Z
---

# research/g2_divergence/c1/affine_filtration_growth_l163/doors/substitution_presentation

[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/_index|..]]

***

**Target.** Make the affine filtration self-similar: the
generation-(g+1) cut family equals the generation-g family composed
with ONE fixed affine substitution. If it lands, the
boundary-consumption exactness becomes a substitution-dynamical
statement -- the shape the exact-cover endgame wants: a single
operator whose iterates generate the whole carrier.

**The candidate.** L163(a) supplies it: S sends p 2^i to p 2^(i+m),
3^b to 3^(b+1), c 2^j to 3c 2^j, and adjoins the new additive term
p 2^i. The rungs already standing: g = 1 is the one-generation cut
family (exact by the boundary-consumption theorem, L133); at g = 2,
L163(a) derives the S-images of the child-level cuts, and L163(b)
shows one of them is genuinely new (not a coordinate of sigma_1).

**Obligation per rung.** Prove cuts(g+1) = S(cuts(g)) EXACTLY -- no
cut missing, none extra. The claim page proves the substitution
identity cut by cut, not the equality of families, so the build is
the equality-of-families statement at g = 2 and at general g.

**Kill test per rung (run first).** Transition-stability of the finite
truncations at generation g+1 -- the adjacent-x witness machinery of L163(b)
generalizes. The outcomes are asymmetric: a counterexample to
cuts(g+1) = S(cuts(g)) kills the PRESENTATION, not the filtration; a truncation
found transition-STABLE would refute the growth conjecture itself (see the
[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/g_induction/_index|g_induction]]
door) -- a major result in its own right.

**Sign discipline.** These cuts are deciders and consume sign at one
named point: the additive term IS the inverse map's -1. Any
schema-grade claim built from them must state in one sentence where
that -1 is consumed, or it dies at the sign wall (the mirror system
flips every additive term's sign).
