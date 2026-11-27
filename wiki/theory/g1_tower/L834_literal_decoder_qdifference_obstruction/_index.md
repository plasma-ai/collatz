---
name: theory/g1_tower/L834_literal_decoder_qdifference_obstruction
desc: |
  Arbitrarily long odd runs followed by zeros prevent either literal
  time-indexed decoder series from satisfying a finite linear
  q-difference equation over rational functions. The obstruction does
  not concern a reindexed series or the arithmetic of one value.
tags: []
sources: []
id: L834
statement: |
  Let w:N->{0,1} have infinitely many zero letters and arbitrarily long
  consecutive runs of one letters. Put O_k=sum_(j<k) w_j and define
  Z_w(X)=sum_(k>=0) (1-w_k)3^(-O_k)X^k and
  B_w(X)=sum_(k>=0) w_k 3^(-O_k-1)X^k, as formal power series over Q.
  Let K be any field
  of characteristic zero and q in K* have infinite multiplicative
  order. For either F=Z_w or F=B_w, there are no r>=0 and rational
  functions P_0,...,P_r,R in K(X), with the P_j not all zero, such
  that sum_(j=0..r) P_j(X)F(q^j X)=R(X) as formal Laurent series.
  Consequently neither series is a component of a finite vector Y
  satisfying Y(qX)=A(X)Y(X)+b(X), with A and b over K(X).
  This concerns the literal time-indexed series, not a series in a
  different variable representing the same specialized value. [map: T tape]
status: proved
tier: 0
lean: Collatz.L834.claim
depends_on: []
created: 2026-10-21T20:00:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L834_literal_decoder_qdifference_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L834_literal_decoder_qdifference_obstruction/_proof|_proof]]: A finite linear q-difference equation has a coefficient recurrence
with an eventually nonzero leading term; a late zero block then
propagates forever. Rational affine changes and finite systems
preserve scalar linear dependence.

***

## Significance

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_decoder_qdifference/_index|literal-decoder source test]]
attempts to use a finite linear q-difference equation to exclude a
natural H1 seed. The hypothesis fails for this choice of generating
variable: long odd runs create unbounded coefficient gaps in `Z_w`.
The rational affine identity between `Z_w` and `B_w` transfers the
obstruction to the usual odd-letter decoder too.

The result makes no claim that `B_w(2)` or `Z_w(2)` is irrational in
the 2-adic field. A different generating function can have the same
specialized value and satisfy a q-difference equation. The research
consumer gives an explicit run-indexed control.

## Proof

The
[[theory/g1_tower/L834_literal_decoder_qdifference_obstruction/_proof|proof extracts a recurrence of bounded width and propagates a sufficiently late zero block]].
It then proves the rational affine relation between the two series
and eliminates any finite auxiliary linear system. No outside
q-difference theorem is used.

## How to verify

Read the coefficient recurrence, its finite exceptional set, the
zero-block propagation and the rational affine identity in the proof.
They are a universal algebraic argument, not an inference from a
finite census. No computational premise or evidence driver is needed.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named in
the `lean:` field, `Collatz.L834.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained (no
report, grade or decision record naming its subject date, paths, scope
and verdict), and no other independent review is retained, so the card
stays author-recorded (tier 0). No Collatz kill follows from this
result.

## Roadmap

The stated obstruction is proved. A value-exclusion method needs a
different representation or approximation construction whose
eligibility follows from the entire natural H1 source.
