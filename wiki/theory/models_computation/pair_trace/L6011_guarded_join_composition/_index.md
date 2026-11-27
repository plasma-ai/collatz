---
name: theory/models_computation/pair_trace/L6011_guarded_join_composition
desc: "Admissible joins compose with multiplied clocks; repetition of a fixed affine source contraction has an integer height bound and a precise numerator-one exception."
tags: []
sources: []
id: L6011
statement: |
  For positive integer shortcut 3x+1 orbits, two actual joining word
  pairs through a common intermediate source compose, with relative
  clocks multiplied and source maps composed. Consider one fixed
  literal joining pair w,v, of lengths N,M and odd counts O,P, with
  relative clock theta=3^(P-O)2^(N-M)=p/q>1 in lowest terms. Its
  source map is f(z)=(qz+d)/p with d integral. If r consecutive
  applications are all admissible at positive integer sources,
  f^r(z)=y, and the fixed point of f is a/b in lowest terms with b>0,
  then q^r divides by-a. If 0<y<=L and y differs from a/b,
  q^r<=bL+abs(a). For q=1, admissibility of two applications forces
  P=O, M<N, and w=v followed by N-M zeros. An admissible integral
  fixed point of a strict-clock pair has a periodic tail and cannot lie in
  a divergent tail class. These conclusions also apply to a fixed
  admissible block of joins treated as one composed pair.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:00:00Z
updated: 2026-10-26T14:13:10Z
---

# theory/models_computation/pair_trace/L6011_guarded_join_composition

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6011_guarded_join_composition/_proof|_proof]]: Orbit alignment proves composition, and divisibility at the rational fixed point bounds repeated joins with bounded positive final source.

[[theory/models_computation/pair_trace/L6011_guarded_join_composition/evidence/_index|evidence/]]: Complete finite source pools certify long first gains and losing branches; exact words test guarded composition and fractional-carry repairs.

***

The [proof](_proof.md) keeps every source congruence when composing
joins. Its repetition bound concerns a fixed literal pair or fixed
block. It neither bounds changing blocks uniformly nor excludes an
early or nonperiodic gain.

## Verification

Author-recorded, tier 0, with no independent review or formal
verification. The [exact evidence](evidence/_index.md) checks guarded
composition, repeated affine maps, the numerator-one exception, and
the finite source pools supporting the examples in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/fractional_carry|fractional-carry construction]].
Those source pools close by reaching the trivial cycle, so the named
inverse maxima have no inverse-depth cutoff.

## Roadmap

The fixed-pair statement is proved at author standing. An unbounded,
source-conditioned choice of different pairs remains open. The
construction page records its full guard, failed repairs, and exact
tests for a proposed continuation.
