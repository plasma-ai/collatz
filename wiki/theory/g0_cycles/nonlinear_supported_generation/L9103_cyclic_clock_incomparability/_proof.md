---
name: theory/g0_cycles/nonlinear_supported_generation/L9103_cyclic_clock_incomparability/_proof
desc: "Logarithmic cycle balance and the exact pointwise comparison it supports."
tags: []
sources: []
created: 2026-10-28T11:51:57Z
updated: 2026-10-28T11:51:57Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9103_cyclic_clock_incomparability/_proof

***

Write T_(q,d)(n)=(qn+d)/2^a, a=v2(qn+d), for positive odd states with
positive tops. A presented cycle can repeat its primitive period. Its
clock is its presented length K and exponent sum A.

## Equal-clock comparison

Multiplying the K row identities and cancelling the cyclic state product
gives

    product_i (1+d/(q*n_i)) = 2^A/q^K.

Every factor is positive. The logarithm of the left side is therefore
the sum in the statement. For

    g(t)=log(1+d/(q*t)),   g'(t)=-d/(t*(q*t+d)),

g is strictly decreasing if d>0 and strictly increasing if d<0 on the
allowed positive domain. Two equal-clock cycles have equal g-sums.
If their sorted states are pointwise ordered, strict inequality at even
one place makes those sums unequal. Thus all order statistics agree.
The cycles share a state, and determinism identifies their primitive
periodic orbit.

This argument is valid for positive rational states as well; it is not an
ordinary integrality criterion. For the native 5x+1 controls, the sorted
states (13,33,83) and (17,27,43) share clock (3,7) and are incomparable.
Thus a smaller minimum need not give pointwise domination.

## One-to-one divisors at positive offset

Now d>0. Suppose two cycles have the same presented length and, under a
bijection, each positive target top q*y+d divides its source top q*n+d.
Then y<=n and v2(q*y+d)<=v2(q*n+d), so A_target<=A_source.
If any target top is strictly smaller, strict monotonicity of g gives

    A_target*log2-K*logq > A_source*log2-K*logq,

a contradiction. Hence all corresponding tops and states agree. The
same reasoning applies after repeating two cycles to equal presented
length if such a divisor bijection exists there.

It does not prohibit a changed-count packet using one donor more than
once or choosing factors from different source phases. It does not rule
out every same-clock selector with a smaller minimum. These qualifications
are essential: the theorem is a comparison constraint, not a universal
obstruction to source-dependent construction.

**Verification.** The proof is author-recorded and self-contained. No
finite check is used as a proof of the all-cycle quantifier.
