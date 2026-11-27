---
name: theory/models_computation/sparse_transport/L8065_primitive_order_height_nonvanishing/_refutation
title: "L8065: Primitive bounded-alphabet contact does not force evaluated nonvanishing \u2014 refutation"
desc: "A same-base bounded-digit series with a negative rational 2-adic value has coprime short forms and a strict order-height surplus that still evaluate to zero."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8065: Primitive bounded-alphabet contact does not force evaluated nonvanishing — refutation

***

The counterexample is self-contained; the common parameters are a comparison with the balanced-pair problem, not a consumed conjectural premise.

This universal claim is false. All conditions are met by the following exact control, while the evaluated form is zero. It is not a binary Collatz trajectory.

A same-base arithmetic control shows
why this alone is insufficient. It is distinct from the binary target.
Put A=3^40, B=2^63 and q=B/A. Start h_0=1 and define

    e_i=(-A h_i) mod B in {0,...,B-1},
    h_(i+1)=(A h_i+e_i)/B=ceil(A h_i/B)>h_i.

This gives a positive integral orbit forever, and its bounded-digit series
E satisfies

    sum_(i<L) e_i q^i+A = A q^L h_L,
    E(q)=-A in Q_2.                              (14.2)

The digit word is not eventually periodic: an eventually periodic bounded
nonnegative digit series evaluates to the same nonnegative rational in
the real and 2-adic fields, contrary to (14.2).

An exact integral-kernel computation at r=8 gives P,Q with degree at most
16, contact order 25, gcd(P,Q)=1, Q(q) nonzero, and P(q)=-A Q(q).
One denominator is

    Q=1-X-X^5-X^9+X^11+X^12+X^14-X^16.

P is the degree-16 truncation of QE; its complete coefficients are in
`assets/witnesses.json` under the arithmetic evidence. Its combined norm has 67 bits. Thus the conservative
integer-form surplus, including the rational value's height, is

    63*25-64*16-67-64=420 bits,

yet the evaluated form is zero. Its first nonzero formal remainder
coefficient has valuation exactly 63; cancellation with later evaluated
terms is possible and occurs. There is no common polynomial factor to
remove. Of the nine basis vectors in the saturated integral kernel, eight
had small forms evaluating to zero; the one displayed by reduction outside
that relation had norm of 562 bits and negative height margin. This is an
observed basis profile, not a lower bound on the best escaping vector.

The larger alphabet is essential. This control does not refute the binary
selector, the small-coefficient lemma, or the literal Collatz source. It
refutes the proposed extension based only on bounded coefficients,
primitivity, order and height. Primitivity alone does not address value cancellation.

## Explicit polynomial witness

Coefficients are listed in ascending degree. With E defined by (14.2), P is the degree-16 truncation of QE. The following integers, together with the digit recurrence, suffice to reconstruct the counterexample without a lattice search.

```text
Q = ["1", "-1", "0", "0", "0", "-1", "0", "0", "0", "-1", "0", "1", "1", "0", "1", "0", "-1"]
P = ["6289078614652622815", "-2934293422202152993", "-2934293422202152993", "6289078614652622815", "-5868586844404305986", "-2934293422202152993", "-2934293422202152993", "-2934293422202152993", "-2934293422202152993", "-9223372036854775808", "-6289078614652622815", "2934293422202152993", "0", "0", "-2934293422202152993", "6289078614652622815", "-12157665459056928801"]
```

There is a short coprimality certificate. Reducing these polynomials modulo
two, set

    S=X^15+X^13+X^9+X^7+X^4,
    T=X^15+X^14+X^13+X^11+X^10+X^9+X^8+X^7+X^3+X^2+X+1.

Direct multiplication gives S P+T Q=1 over F_2. Since Q has leading
coefficient -1, a nonconstant common primitive integer factor would retain
positive degree modulo two, which this identity excludes. The rational
evaluation and formal contact follow directly by substitution and the
first 26 digits of the displayed recurrence; the evidence performs these
exact operations on the retained witness.


## Verification scope

This is a complete author argument for the stated scope. Exact finite tests check the displayed identities and retained witnesses; they do not extrapolate to unproved continuations. No independent verification tier is claimed.
