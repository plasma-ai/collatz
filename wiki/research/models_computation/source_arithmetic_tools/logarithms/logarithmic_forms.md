---
name: research/models_computation/source_arithmetic_tools/logarithms/logarithmic_forms
title: "Bounded logarithms and the full height cost"
desc: "The positive two-log conductor calibration succeeds, while the actual source bundles retain growing rational heights."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Bounded logarithms and the full height cost

***

## Positive conductor calibration

The bounded-height calibration is

```text
2^A>3^k, k>=2  implies  2^A-3^k>2^(A-k).
```

This is the L10650 application, re-derived here using
[[../library/matveev_2000_linear_forms/_index|Matveev's published Theorem 2.1 as the external separation premise]].
The internal proof of the published general theorem is not reconstructed.

Suppose D=2^A-3^k is positive and D<=2^(A-k). Then A<2k: at
A>=2k, the ratio D/2^A is already too large for k>=2. Unique
factorization makes Lambda=A log 2-k log 3 nonzero, and

```text
0<Lambda=-log(1-D/2^A)<2^(1-k).
```

Use two independent rational logarithms with height parameters
log 2, log 3. The coefficient parameter
B=max(1,A log 2/log 3,k) is below 2k. In the printed Theorem 2.1
normalization the degree and real-embedding parameter are one;
C(2,1)=387072e^3, C0<22, Omega<2 and
W0<2(1+log(2k)). Thus

```text
387072*27*22*2*2=919683072<10^9,
log Lambda> -10^9(1+log(2k)).
```

For k>=K=10^12 the upper and lower bounds contradict one another.
At K use log 2>1/2 and 2K<2^41; the difference thereafter has
derivative greater than 1/2-10^9/K>0.

For the intermediate range put theta=log 3/log 2 and use the exact
rational approximant

```text
p0=8573543875303, q0=5409303924479,
gcd(p0,q0)=1, q0>K, K|theta-p0/q0|<1/(2q0).
```

The evidence certifies the last inequality with 120 terms of
log x=2 sum z^(2i+1)/(2i+1), z=(x-1)/(x+1), at x=2 and 3/2.
Its omitted positive tail is at most
2z^241/(241(1-z^2)). For 1<=k<K, Aq0-kp0 is a nonzero integer,
so |A-k theta|>1/(2q0) and |Lambda|>1/(4q0). For k>=46 this
contradicts Lambda<2^(1-k), since 2^-45<1/(4q0). The remaining
44 cases k=2,...,45 are exact integer checks at the least possible A;
D/2^(A-k) increases with A.

This succeeds because the algebraic heights stay fixed and the demanded
smallness is linear in k, while the logarithmic loss grows as log k.
It says nothing about an endpoint whose height grows with k.

## Rational two-adic specialization

[[../library/bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud--Laurent's published Theorem 3 supplies the independent rational two-unit estimate used for comparison]].
For reduced odd u,v, multiplicatively independent 3 and u/v, and
positive integer m, put H=max(log|u|,log|v|,log 2). All logarithms
in this formula are natural:

```text
v2(3^m-u/v) <= 48/(log 2)^4 * (log 3)*H
  * max(log(m/H+1/log 3)+log(log 2)+.4, 10 log 2, 10)^2.
```

The dependent cases u/v=+-3^c are separated and treated by elementary
valuation identities. A zero form is never passed into this theorem.
The implementation's floating evaluations of this bound are diagnostics;
all native identities, reductions and valuations are checked exactly.

## The GE forms and their remaining height

Put p=243,q=128 and qy_(i+1)=py_i+115e_i with e_i binary.
On a constant run of m labels, z=y+e satisfies q^m|z; write z=q^m W.
A switch adds e=+1 or -1 to p^m W. The local two-log form therefore
uses 3 and -e/W, exponent 5m, and the full height log W. It is useful
only when its bound is smaller than the demanded valuation. One always
has the elementary ceiling v2(p^m W+e)<=log2|p^m W+e|.

Let m0 be the initial run length, W0=z0/q^m0, and M the final
switch position. The complete signed deposit gives

```text
E=sum_switch e_j p^(M-j)q^(j-m0),
p^M W0+E=q^(M-m0)z_M.
```

E is odd and prime to three. Alternating signs give
(1-q/p)p^(M-m0)<=|E|<=p^(M-m0). Bundling gives just two
rational logarithms, 3 and -E/W0. After the entire gcd reduction,
its height is at least

```text
(M-m0)log p+log(1-q/p)-log W0.
```

At a fixed source W0 is fixed, so this height grows. Failed adjacent
merging of unit terms is not a proof that every bounded-rank reduction
is impossible: the displayed two-log bundle is already such a reduction.
The unpaid quantity is its height.

The finite domain of all 8190 words through length 12 has 41051
independent local forms and 8166 independent full-source forms. No
displayed bound beats its required price in this sample. The complete
identities and dependence tests precede the floating diagnostics.

An elementary few-switch bound also survives. With
alpha=log2(p/q)/log2 q and L0=log2(z0+1/(p/q-1)), integrality
at each run yields

```text
B < ((1+alpha)^(r+1)-1)*L0/(alpha*log2 q).
```

This bounds length for fixed source and fixed switch count. It does not
reduce all difficult histories to bounded run lengths: growing switch
count and unbounded intermediate runs remain possible.

## Controls

The 3x-1 cycles through 5 and 17 have (odd count,length)=(2,3)
and (7,11), with 2^length-3^odd equal to -1 and -139. They fail
the positive-defect hypothesis. Their matching homogeneous coordinate
is zero, so the positive source coordinate in the GE price is absent.
The 5x+1 cycles through 13 and 17 both have multiplier 125/128<1
and conductor gap 3, smaller than 2^(7-3). The ternary conductor
gap therefore does not transfer to that multiplier. Imposing the GE
seven-letter words instead gives quinary multiplier 3125/128 and
tolls 1187,1087, with difference 100 rather than a unit switch.
