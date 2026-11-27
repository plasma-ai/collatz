---
name: theory/g0_cycles/L2559_minimum_arc_root_bound/_proof
desc: "Deleting the minimum outgoing edge gives a positive complementary root below b(K-1), with conductor cancellation when that exponent is one."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2559_minimum_arc_root_bound/_proof

***

Let x_0=n be the minimum of a positive primitive
3x+b odd cycle, with b>0 and K>1. Delete its first outgoing edge,
whose exponent is a_0. The complementary K-1 arc runs from
x_1=(3n+b)/2^a_0>n to n. Its affine map is lambda y+beta with beta>0.
Since its endpoint is smaller than its input, lambda<1. Its positive
fixed root z therefore satisfies 0<z<n. With R=2^A/3^K,

    z = [3n(R-1)-b]/[3R-2^a_0].

In fact z<b(K-1). If a_0>=2, x_1>n implies
n<b/(2^a_0-3)<=b, which already proves the bound. If a_0=1, put
t=n/b. The full literal product gives

    1<R=product_i(1+b/(3x_i)) <= (1+1/(3t))^K.

When t<=K-1, use z<n. Otherwise 3t>K and the binomial comparison

    (1+1/(3t))^K < 1/(1-K/(3t))

gives R-1<K/(3t-K). The desired inequality is equivalent to
3(t-K+1)(R-1)<K, which follows because 3(t-K+1)<3t-K for K>=2.
Thus every stated bound follows from one source cycle and its actual
incident arc, not from an arbitrary word family.

For a_0=1 the full and complementary determinants are coprime:

    2D_complement - D_source = 3^(K-1),
    gcd(D_source,3)=1.

Hence the native projection of this proper-arc root has g=1 even for
a rational source of conductor q dividing D_source. In the unit case
its projected positive odd seeds are at most K. On a hypothetical
nontrivial ordinary source, n>=3 and its minimum's outgoing exponent
must be one, so this construction supplies ordinary seeds uniformly.
It does not establish that any is a nontrivial periodic point.
