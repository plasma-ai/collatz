---
name: theory/models_computation/weak_proper_interpretations/L5314_character_comparability_obstruction
desc: "A weak value uniformly comparable to one positive letter character is bounded."
tags: []
sources: []
id: L5314
statement: |
  Suppose V is weak on every canonical occurrence of the eleven rules of L5300 and c chi(w)<=V(w)<=C chi(w) for all mixed words w, where 0<c<=C are fixed and chi is a product of strictly positive letter weights. Then every letter weight is one and V is bounded. In particular such V is not uniformly proper on binary words.
status: proved
tier: 0
depends_on: ["L5300"]
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5314_character_comparability_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Proof

**Dependency roles.** [[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|L5300 supplies the finite rule paths]].
For any carry l->r, rewrite the copies in l^k one at a time to reach r^k.
The comparison gives C chi(l)^k>=c chi(r)^k. Taking k-th roots and limits
gives chi(l)>=chi(r). The four count-changing carries imply

    lambda_0>=lambda_1,  lambda_2>=lambda_1,
    lambda_f/lambda_t>=lambda_0/lambda_1,
    lambda_t/lambda_f>=lambda_2/lambda_1.

All four ratios are one. Write the common binary weight as a and the
common ternary weight as b. The exact paths t^k->*2^k and
2^k->*b(2*3^k-1) yield, after k-th roots,

    a>=b,  b>=a^(log_2 3).

Also f^k->*empty and V(empty)>=c imply a>=1. Since log_2 3>1, these
inequalities force a=b=1. Thus c<=V(w)<=C everywhere.

## Norm consequence

Let all letter matrices be invertible d-by-d real matrices, fix nonzero
s and a positive definite quadratic readout, and assume the Euclidean
condition numbers of **all mixed products** A_w are bounded by K.
Their singular values lie between

    K^(-1)|det A_w|^(1/d) and K|det A_w|^(1/d).

Indeed their geometric mean lies between their minimum and maximum, whose
ratio is at most K. The quadratic value is consequently bounded above
and below by fixed positive multiples of |det A_w|^(2/d), the character
with letter weights |det A_a|^(2/d). Such a norm interpretation cannot
be both weak and proper. A condition-number bound only on binary products
does not supply the mixed-word comparison used in this proof.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
