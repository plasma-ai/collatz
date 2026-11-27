---
name: theory/spine_potential/L10843_sampled_half_descent_renewal/_proof
desc: "Exact geometric resets pay their incoming source measure without assuming that any terminal head ends."
tags: []
sources: []
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:37:23Z
---

# theory/spine_potential/L10843_sampled_half_descent_renewal/_proof

***

**Verification.** Author-recorded complete argument for the stated renewal and
payments. No complete late-head estimate is proved.

Use the definitions of the [claim](_index.md). The construction reuses the
half-descent mechanism of [[theory/spine_potential/L8953_half_descent_green_identity/_index|L8953]],
here on the diagonal sampled law of
[[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|L10835]].
The ordinary and sampled decompositions have different heads and exponents.

## Finite partition and terminal heads

At a completed sampled half descent put Lambda(z)=lambda_tau_gamma(z)(z).
Positive affine carry gives Lambda(z)<=L(z)/z<=1/2. Starting from m,
the strictly decreasing integer chain z_0,z_1,... has finitely many members,
even if its last head has no exit. Multiplicativity gives

```text
Pi_i(m)<=z_i/m,          Pi_i(m)<=2^(-i).
```

For a finite sample horizon N, partition the indices 0,...,N-1 at reset
times strictly before N. A segment owns its initial sample and excludes
the next reset sample, which belongs to the next segment. A reset exactly
at N belongs only to the outgoing boundary. Restarting the actual integer
trajectory at z_i adds its local ordinary time and odd count to the original
ones, so every term has precisely its original coefficient w(m)Pi_i(m)^sigma.
The outgoing term at N retains lambda_tau_N(m)^sigma and R^N(m).
There is no discarded terminal head or duplicate boundary term.

Monotone convergence of this nonnegative partition, followed by Tonelli,
gives the extended identities

```text
S(m)=sum_i Pi_i(m)^sigma A(z_i),
D_K=sum_z b_K(z)A(z),             D=sum_z b(z)A(z).
```

A terminal head may have infinite cost. These identities do not assume
L529 or even pointwise finiteness of all heads.

## Complete incoming mass

The chain has at most one member in each dyadic band. Consequently

```text
sum_z b_K(z)<=V_K/(1-2^(-sigma)),
b_K(B_H)=0 (H>K),               b_K(B_K)=V_K,
b_K(B_H)<=2^(sigma(H+1-K)) V_K  (H<K).
```

For the last inequality, the possible root in B_H is less than 2^(H+1)
and its original source is at least 2^K. Sum at most one term per original
source, using Pi_i<=z_i/m. The source-band estimate
[[theory/spine_potential/L10836_diagonal_source_charge_identities/_index|L10836 gives V_K=O(2^(-3K/4))]]:
writing a=2^(7/5)<3, the divisor expansion
a^j=1+(a-1)sum_(i=1)^j a^(i-1) gives sum_(m in B_K)a^v3(m+1)=O(2^K).
The layer counts are at most 2^K/3^i+1, with the last layer at
i<=log_3(2^(K+1)); both the geometric part and rounding part are O(2^K).
Multiplication by (m+1)^(-7/4) gives the estimate.

Thus

```text
b(B_H)<=V_H+2^sigma sum_(K>H)2^(-sigma(K-H)) V_K
       =O(2^(-3H/4)).
```

In particular every b(z) is finite, sum_z b(z) is finite, and all moments
sum_z b(z)(z+1)^kappa with kappa<3/4 are finite. No pointwise domination
b<=Cw or complete-residue renewal is used. Equivalently the half-reset
operator Q has l1 norm at most 2^(-sigma), and b=sum_(i>=0)Q^i w=w+Qb.

## Paid sampled ages

Let d=log_2 3. Since T(x)+1<=(3/2)(x+1), for 0<=u<=ell(x), x>=2,
T^u(x)+1<=(3/2)^ell(x)(x+1)<=(x+1)^d. The case x=1 follows directly.
Induction and positive carry give

```text
R^j(z)+1<=(z+1)^(d^j),
lambda_tau_j(z)^sigma<=2^sigma(z+1)^(sigma(d^j-1)).
```

The j=0 term is exactly 1. For j=1 and j=2 the exponents are
approximately 0.204737 and 0.529237, both below 3/4. The incoming moments
therefore pay ages 0,1,2, even without their survival indicators. This
statement pays sampled terms, not every ordinary time inside those windows.
At j=3 this crude exponent is approximately 1.043558; the bound no longer
proves summability. This is not a counterexample to the actual age-three sum.

## Remaining quantitative implication and controls

Deleting the three paid ages shows that L10845 is equivalent to D<infinity.
The consumer L10835 then gives L529 and its recorded polynomial excursion
consequence. Necessity of this quantitative norm for L529 is unknown.
For native 3x-1 the sampled state 10 is fixed with multiplier 9/8; the
positive-carry contraction and positive-cycle argument fail. For native
5x+1 the half-reset contraction remains valid, but the homogeneous moment
[2^(-sigma)+(5/2)^sigma]/2 is greater than 1 for every sigma>0. Its derivative
at zero is (1/2)log(5/4)>0 and strict convexity proves this assertion.
Paid incoming mass alone therefore supplies no false conclusion for either
control. The original quarter-moment and large-source-tail losses remain.
