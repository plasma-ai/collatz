---
name: theory/models_computation/pair_trace/L6081_finite_source_completion_consumer/_proof
desc: "Monotone real completion, finite-source compactness and shifted close-gap donors prove the conditional consumers."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/pair_trace/L6081_finite_source_completion_consumer/_proof

***

Write L_t(x)=2^t T^t(x)/3^O_t(x). Each odd step adds a positive
increment and each even step leaves L_t unchanged. Thus L_t is
nondecreasing. By [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's
reciprocal bound]], every divergent positive integer has finite L(x)>x.
Indeed a divergent orbit never repeats, and
L_t(x)=x*product_(odd i<t)(1+1/(3*T^i(x))). The uniform finite-prefix
reciprocal bound controls the logarithm of this product independently of t.
At least one odd step occurs, giving strict inequality L(x)>x.
Given one divergent source with completion L0, only finitely many positive
integers can have completion at most L0. A global minimum therefore exists;
choose the least integer among ties.

For every prefix of a divergent source,

```text
L(T^k(x))=A_k(x)L(x).
```

Consequently a global minimum n has A_k(n)>=1 at every k.

## Bounded completion forces divergence

A positive orbit not tending to infinity visits some finite interval
infinitely often. It repeats a state and becomes periodic. For a positive
cycle there must be an odd step; its affine equation is
z=H z+C/2^ell with C>0, so H<1. Its
normalized completion along repeated cycles grows without bound.
Therefore a positive integer with bounded L_t must diverge.

If a fixed finite S supplies the displayed pairs with M_j tending to
infinity, one m in S occurs at unbounded times. Monotonicity gives
L(m)<=L(n). It diverges by the preceding paragraph and contradicts either
minimality or the least-integer tie-break. A growing pool would not justify
this pigeonhole step. The output times need not equal the original times.

## Strict separation of the source minima

Put A=110, B=101, C=011. Their three-step maps are (9x+D)/8 with
D=5,7,10 respectively. An infinite A/B orbit diverges geometrically and
has n+5<=L(n)<=n+7. An infinite A/B/C orbit similarly has
m+5<=L(m)<=m+10: its normalized block increments are
(D_j/9)(8/9)^j, whose coefficients sum to one.

At a global minimum in A/B, a first B block at index j=0,1,2 would have
two-symbol prefix clock (9/8)^j(3/4)<1. Thus the first three blocks are A,
and n=507 modulo 512. Both a_h and b_h are nondecreasing positive
integers with b_h<=a_h<=n, so they stabilize at a<=n and b<=a.
The stabilized integers themselves follow their respective infinite codes.
If a<n, then a<=n-512 and L(a)<=a+7<n+5<=L(n), a contradiction.

If b<=n-6, L(b)<=b+10<n+5<=L(n), also a contradiction. In the remaining
range n-5<=b<n, use n=3 modulo 8 and the balanced-code source residues
1,3,6 modulo 8. The only possibilities are:

- b=n-5 is even. Its actual smaller divergent source T(b)=b/2 has
  L(T(b))=L(b)/2<=(n+5)/2<L(n).
- b=n-2 has first block B. Its actual smaller divergent source
  T^2(b)=(3b+1)/4 has L(T^2(b))=(3/4)L(b)<=(3/4)(n+8)<n+5,
  since n>=507.

These shifted donors need not remain in the output language. Hence b=n
as well. Cofinal strict separation b_h<a_h is therefore sufficient to
exclude this minimizing-source case, although it is not proved here.

## The two-source alternative

For n=507 modulo 512 the integers m1=(n-15)/4 and m3=(11n-57)/16
are positive and smaller than n. If their minimum finite completion is at
most n+5 for arbitrarily large block horizons, at least one fixed member
of this two-element pool has completion at most n+5<=L(n). Apply the
finite-pool result, including the tie-break in the equality case.

## Controls and scope

For 3x-1 a positive cycle can have H>1, so bounded completion does not
force divergence; the cycle through 5 also makes both source minima equal
5. For 5x+1 the first-B prefix clock is 5/4, so the first-three-A deduction
does not transfer. Neither argument excludes all words for that map.

This is a consumer for a restricted minimizing-source case. Arbitrary-source
A/B escape implies that case exclusion, but the reverse is not proved: the
new divergent donor may leave the code. A supplier for every global minimum
would exclude divergence, while this one-language consumer alone does not.
No strict-weakness classification against the full conjecture is asserted.
