---
name: theory/g2_divergence/L4912_bounded_edit_common_future/_proof
title: "Bounded parity edits characterize a common future: proof"
desc: "A quantitative ordinary-integer bound makes bounded-edit supply from a fixed proper-height bank equivalent to a cheaper common future."
tags: []
sources: []
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T12:50:00Z
---

# Bounded parity edits characterize a common future: proof

***

## Quantitative separation

Let M=max(n,m)+1<=2^C. At a matched run of ell parity letters
starting at clocks i,j, put q=max(i,j), a=T^i(n), b=T^j(m).
The same parity word has affine slope 3^p/2^ell, so integrality of
both endpoints forces 2^ell to divide a-b. Disjoint forward orbits
make this difference nonzero. Positive ternary growth gives

```text
2^ell<=|a-b|<M*(3/2)^q<=2^(C+3q/5).
```

The last strict inequality is valid at positive q because (3/2)^5<8;
at q=0 strictness comes from |a-b|<M. Thus ell<C+3q/5.

An alignment with k edits consists of k+1 matched runs separated by
k edit columns, with empty matched runs allowed. Each edit increases the
maximum clock by at most one. Starting at zero, the successive clocks
are strictly bounded by the recurrence

```text
Q_next=(8/5)Q+C+1.
```

One additional application bounds the last matched run, with a harmless
extra one. Its (k+1)-fold value is
(5/3)(C+1)((8/5)^(k+1)-1), proving the stated estimate.

## Fixed original bank

J(x) is a positive integer at least x+1. The strict bank B(n) is
finite and every member satisfies m+1<=J(n). Also n+1<=J(n).
Thus C=ceil(log2 J(n)) works uniformly for the bank. If no member
has a common future with n, the quantitative bound limits all prefix
lengths for every fixed edit allowance, contradicting (a).

Conversely, if T^a(n)=T^b(m), edit the two finite initial parity words
and match arbitrarily long identical tails. The edit allowance is at most
a+b, independently of the tail length. This proves (a) from (b).

## Same-word isolation as a local special case

For a literal word of length t with p odd steps,
F_w(x)=(3^p x+C_w)/2^t. Its integral sources are one residue class
modulo 2^t. Conversely endpoint integrality forces each prescribed parity:
reduce the first numerator modulo two, take its integral first step and
continue inductively.

If a source m follows n's same word through t>=d(n)+1, their initial
depths agree because the first even step has occurred. Then J(m)<J(n)
would require m<n. Once 2^t>=n, no such positive m exists in n's
residue class. More generally, every fixed length-t parity class has at
most one member of B(n) once 2^t>=J(n).

## Scope and controls

The theorem does not obstruct finding a cheaper common future; that would
supply the desired descent on its covered input. It says that bounded-letter
editing does not weaken that task. A genuinely nonjoining
construction must have unbounded edit count, at least logarithmic in the
matched clock by the estimate. The theorem does not count an arbitrarily
long block insertion as one edit and does not exclude changing long blocks.

The ordinary magnitude of a nonzero integer divisible by 2^ell is
essential. A two-adic difference has no such positive real lower bound.
The exact tests retain disjoint signed ternary cycles at 1,5,17 and
quinary cycles at 1,13,17. The signed version has the same estimate;
for the quinary bound use (5/2)^2<8, giving factor 5/2 and coefficient
2/3 in place of 8/5 and 5/3. Their increasing edit costs violate no
conclusion and no control cycle is excluded. Five ordinary ternary pairs
verify the converse using actual asynchronous common futures. ∎
