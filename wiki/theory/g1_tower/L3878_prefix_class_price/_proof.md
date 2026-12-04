---
name: theory/g1_tower/L3878_prefix_class_price/_proof
desc: The best source-class-certified primitive gain is bounded above and below by the canonical positive residue, isolating the stabilization gap.
tags: []
sources: []
created: 2026-10-28T21:07:58Z
updated: 2026-10-28T21:12:46Z
---

# theory/g1_tower/L3878_prefix_class_price/_proof

***
## A constructive lower bound

Write M_0=2^K and B_0=2^ceil(K/2). We construct a nonzero integer
pair (a,b) with a rho+b=0 modulo M_0, whose form is nonzero at
every positive member of the class. Divide by its full gcd g at the
end. The resulting primitive form has valid valuation K-v2(g);
its gain improves by log2(g)-v2(g)>=0.

If rho<=B_0, take

    a=floor(M_0/rho), b=M_0-a rho.

Here a>0 and b>=0, so the form is positive on positive integers.
Also a rho<=M_0 and b rho<rho^2<=B_0^2<=2M_0. Thus

    max(|a|,|b|) rho<=2M_0,

and the gain before primitive division is at least log2(rho)-1.
The equation a rho+b=M_0 also shows v2(g)<=K.

If rho>B_0, run the Euclidean algorithm on M_0,rho until its first
remainder r<=B_0. Write r=a rho modulo M_0 using its signed
Euclidean coefficient. Let r'>B_0 and a' be the previous remainder
and coefficient. The usual consecutive-remainder determinant identity,
obtained inductively from the Euclidean update, is

    |a|r'+|a'|r=M_0.

The coefficients alternate in sign after the initial pair, so this
is an equality of positive quantities, also valid when r=0.
It gives 0<|a|<M_0/B_0<=B_0. The pair (a,-r) has norm at most B_0.
Any positive integer zero has size at most B_0<rho, and hence is
absent from the positive class. Its gain is at least

    K-log2 B_0=floor(K/2).

Primitive division preserves the zero set and can only improve this
bound. Its gcd has binary valuation at most K, since its nonzero
coefficient a has absolute value below M_0. This proves the lower
bound without a lattice-volume or irrationality assumption.

## Upper bound and coherent prefixes

For any admissible primitive pair and valuation V, test the form at
the smallest positive member rho itself. Nonvanishing, integrality
and divisibility give

    2^V <= |A rho+B| <= max(|A|,|B|)(rho+1).

Thus G_K(rho)<=log2(rho+1). This bound requires that both divisibility
and nonvanishing hold on the entire stated class. A stricter endpoint
condition, including its oddness, can select a smaller class and
must retain the extra congruence bit. No bound for that smaller
class is inferred by dropping its restriction.

For coherent prefixes rho_(n+1)=rho_n modulo 2^K_n, with K_n
increasing, their canonical representatives are nondecreasing.
If bounded they stabilize at a positive integer U and all G values
are at most log2(U+1). If unbounded, both rho_n and K_n tend to
infinity, and the constructive lower bound tends to infinity.
This proves the stated equivalence.

On an actual orbit from one fixed positive integer u_0,
rho_n=u_0 modulo 2^K_n and therefore rho_n=u_0 for all sufficiently
large n. To obtain a contradiction from this comparison, one must
prove that the prescribed H1 ancestry excludes such stabilization.
That assertion is not proved here. The theorem characterizes the
price of class-certified forms; it supplies no H1-specific estimate.

For N>=3 complete rows, the
[[theory/g1_tower/L3877_native_cubic_transport/_index|native cubic]]
realizes these forms at both phases with full endpoints and residuals.
That realization is an application, not a premise of the elementary
class-price inequalities.

## Nonvanishing can require less than two independent forms

A nonzero primitive pair has a positive integer root only when
|A|=1 and -B/A is positive. The cases A=0, or |A|>=2, are immediate;
when A divides -B, primitivity forces |A|=1. Coefficients of the same
sign also certify nonvanishing. A root below rho can be excluded
using the known class even when these simpler tests do not apply.

For a constant-depth unit-gap block, let
a=q^d-2^(d+1), sigma in {-1,1}, and K=N(d+1). The recurrence

    q^d u_i+sigma=2^(d+1)u_(i+1)

implies a u_0+sigma=0 modulo 2^K: indeed the quantities
w_i=a u_i+sigma obey q^d w_i=2^(d+1)w_(i+1).
Thus the primitive vector (a,sigma) belongs to Gamma_K.
For any independent vector (c,e) in Gamma_K,
a e-sigma c is a nonzero multiple of 2^K. Hence

    max(|c|,|e|)>=2^K/(|a|+1).

The same bound on paid primitive gain holds even if a raw independent
vector has a gcd refund: for a primitive independent form with valid
valuation V, the determinant with (a,sigma) is divisible by 2^V,
giving V-log2 max(|c|,|e|)<=log2(|a|+1).
Two independent forms therefore impose an unnecessary bounded bottleneck
when the short form already has no positive integer zero.

For q=3, sigma=+1, d=3, the short form is 11u+1 and has gain
4N-log2(11), unbounded with block length. For q=3, sigma=-1, d=2
it is u-1 and vanishes at the actual constant-depth cycle source 1.
For q=3, sigma=+1, d=1 it is -u+1 and again vanishes at source 1.
The class-certified construction correctly rejects these zeros.
For q=5, sigma=+1, d=3, the form 109u+1 excludes only that
constant-depth infinite word. It is not a general exclusion of
multiplier-five divergence.

These controls have bounded depth and do not refute an H1-only
successive-minimum assertion. They show precisely why that assertion
is stronger than positive-integer nonvanishing requires.
