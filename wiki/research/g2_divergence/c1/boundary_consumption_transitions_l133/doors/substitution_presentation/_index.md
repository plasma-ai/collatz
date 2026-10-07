---
name: research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/substitution_presentation
desc: |
  Open door: prove the affine filtration is SELF-SIMILAR -- the
  generation-(g+1) cut family equals the generation-g family
  composed with one fixed affine substitution S. The substitution
  candidate is read off the proved one-generation pullback law; the
  open content is the exact equality of cut families at every rung
  (none missing, none extra). If it lands, the claim becomes a
  substitution-dynamical exactness statement.
tags: []
sources: []
status: open
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T21:02:06Z
---

# research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/substitution_presentation

[[research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/_index|..]]

***

**Status: open** (the claim's roadmap item on the filtration's
presentation, beside its named open item, the no-stable-truncation
conjecture; nothing on the claim page depends on it).

**The target.** The filtration-growth computation of _proof.md pulls
one generation back through v = (2^m u - 1)/3 and sends the cut
p 2^i v <= 3^b N + c 2^j at the child to the parent cut
p 2^(i+m) u <= 3^(b+1) N + 3c 2^j + p 2^i.
Read as an operation on cut data this is a single affine substitution

    S : p 2^i -> p 2^(i+m),  3^b -> 3^(b+1),  c 2^j -> 3 c 2^j,
        adjoin the new additive term p 2^i,

applied per branch exponent m. The target is the exactness of the
presentation: for every generation g, the generation-(g+1) cut family
is EXACTLY S applied to the generation-g family -- no cut missing,
none extra. The pullback direction (S of a generation-g cut is a
valid generation-(g+1) cut, so the image family SUFFICES) is the
_proof.md's computation; the equality of families is the build. If it
lands, the claim's growing filtration becomes a
substitution-dynamical exactness statement -- the shape an
exact-cover endgame wants, since self-similar cut families are the
kind of object equidistribution and renormalization arguments can
consume whole.

**Kill test first.** The cheap falsifier is transition-stability of
the finite truncations at generation g + 1: adjacent-x witness pairs
at matching scale K generalize the straggler machinery of the
measured ladder, and a single pair separated by a cut outside the
image of S kills the PRESENTATION (not the filtration). The reverse
kill is stronger than a failure: a truncation found
transition-STABLE would refute the claim's own no-stable-truncation
conjecture -- a major result in its own right, not a presentation
failure.

**Sign discipline.** These cuts are DECIDERS, and they consume the
sign of the map at exactly one named point: the additive term is the
-1 of the inverse map (clause (a)). Any schema-grade claim built on
the substitution presentation must state in one sentence where that
-1 is consumed, or it degenerates into a lattice statement the
straggler data already refutes. Value-grade sign asymmetry enters
only through closed-relation structure (the telescoping of the
affine offsets to endpoint value ratios -- a separate claim's
subject, referred to here generically).

**Standing rungs.** Generation 1 is the claim's own cut family,
one-generation exact by clause (b). The g = 1 -> 2 growth step
(sigma_1 is not two-generation determining, with explicit adjacent-x
witness pairs separated by a two-additive-term cut) was later
established as its own claim (L163, affine filtration growth), which
also proves this door's candidate substitution as a general
identity; the exact generation-2 cut family is not established
there. That claim extends this page and is not part of it.
