---
name: theory/models_computation/sparse_transport/L8065_primitive_order_height_nonvanishing
title: "L8065: Primitive bounded-alphabet contact does not force evaluated nonvanishing"
desc: "A same-base bounded-digit series with a negative rational 2-adic value has coprime short forms and a strict order-height surplus that still evaluate to zero."
tags: []
sources: []
id: "L8065"
statement: "For A=3^40, B=2^63 and q=B/A, every non-eventually-periodic series E(X) with integer coefficients in {0,...,B-1} and rational value E(q)=-A in Q_2 has the following property: if coprime integer polynomials P,Q of degree at most D have Q(q) nonzero, Q E-P of order at least J, and A^(D+1)(||P||_1+||Q||_1)<2^(63J), then Q(q)E(q)-P(q) is nonzero."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8065: Primitive bounded-alphabet contact does not force evaluated nonvanishing

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8065_primitive_order_height_nonvanishing/_refutation|_refutation]]: A same-base bounded-digit series with a negative rational 2-adic value has coprime short forms and a strict order-height surplus that still evaluate to zero.

***

For A=3^40, B=2^63 and q=B/A, every non-eventually-periodic series E(X) with integer coefficients in {0,...,B-1} and rational value E(q)=-A in Q_2 has the following property: if coprime integer polynomials P,Q of degree at most D have Q(q) nonzero, Q E-P of order at least J, and A^(D+1)(||P||_1+||Q||_1)<2^(63J), then Q(q)E(q)-P(q) is nonzero.

## Conventions and scope

Formal order is the first nonzero coefficient degree. Evaluations of E are in Q_2; finite polynomial height estimates use the ordinary absolute value. The exhibited pair has D=16, J=25 and combined norm of 67 bits; A has 64 bits, so the stated strict inequality holds with at least the conservative 420-bit surplus. This refutes a generic bounded-alphabet supplier, not the binary-alphabet theorem L8064.

**Dependency roles.** The counterexample is self-contained; the common parameters are a comparison with the balanced-pair problem, not a consumed conjectural premise.

## Standing and verification

The [refutation](_refutation.md) is author-recorded at tier 0. No independent review, formal verification or proof of the full conjecture is asserted. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/_index|The exact arithmetic evidence retains the finite witnesses and reconstructs their original sources]].

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/main.py
```

## Roadmap

The stated refutation is complete at author standing. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The full transport sketch distinguishes these restricted estimates from the open positive exit occupation]].
