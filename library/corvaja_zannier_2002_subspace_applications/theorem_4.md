---
name: corvaja_zannier_2002_subspace_applications/theorem_4
title: "Theorem 4: approximation with one distinguished S-integer"
desc: |
  Exact-unit specialization of the arbitrary-place approximation
  theorem, with scalar-product height and the required nonvanishing
  of every subsum containing the distinguished summand.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Theorem 4: approximation with one distinguished S-integer

**Source.** [[corvaja_zannier_2002_subspace_applications/_index|The
journal edition]], printed page 324; notation on page 320 and proof
on pages 327–330, using Lemma 1 on pages 325–327.

## Statement used

Fix a number field K, a finite set S of its places containing the
archimedean places, and v in S. Normalize absolute values to give the
absolute logarithmic Weil height

```text
h(x) = sum_u log max(1,|x|_u),       H(x) = exp(h(x)).
Hhat(w) = product_(i=0)^N H(w_i).
```

For fixed N≥1, nonzero coefficients c_0,…,c_N in K, and δ>0,
there are only finitely many tuples w in (K*)^(N+1) satisfying
all of the following:

- w_0 is an S-integer;
- each w_i, i≥1, is an S-unit with h(w_i)>0;
- `|sum_(i=0)^N c_i w_i|_v < H(w_0)^(-1) Hhat(w)^(-δ)`;
- for every I⊆{0,…,N} containing 0, `sum_(i in I) c_i w_i != 0`.

This is a specialization, not the full printed statement. In that
statement the other coordinates may satisfy
`h_S(w_i)+h_S(w_i^(-1)) < ε h(w_i)`, the right side has the additional
factor `H_S(w_0)^(-(N+1))`, and δ>(N+2)ε. Here
`h_S(x)=sum_(u outside S) log max(1,|x|_u)`.
Choose 0<ε<δ/(N+2): exact units and integrality supply those conditions.
In particular Hhat is not projective height, and w_0 is not required
to be a unit. The source allows algebraic coefficients; the applications
here require only rational signs.

## Proof mechanism and scope

The Subspace Theorem puts an infinite violating family in a fixed
hyperplane. Eliminating one unit coordinate retains the distinguished
coordinate and decreases the scalar-product height. Induction produces
a relation on a truncated coordinate set. A maximal space of relations
therefore meets Lemma 1's hypotheses, which force a relation with
coefficients zero or one and distinguished coefficient one. This is the
forbidden subsum. The reduced tuples remain infinite: otherwise their
nonzero errors would take finitely many values while tending to zero.

**Standing.** Statement checked; the cited proof was read, with no
independent verification asserted. The applications invoke this
published theorem, including its Subspace Theorem input.
