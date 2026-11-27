---
name: theory/spine_potential/L10836_diagonal_source_charge_identities/_proof
desc: "Original seed and core payments make two exact finite-boundary charge identities sufficient for diagonal Green finiteness."
tags: []
sources: []
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10836_diagonal_source_charge_identities/_proof

***

**Verification.** Author-recorded complete conditional argument. No uniform
source-charge estimate is established by the identities or finite tests.

Use the definitions of
[[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|the diagonal consumer]],
including p=7/5, sigma=7/20, w=v^p, H_sigma, e_(K,g), D_K and D.
Put r_sigma(x)=lambda_ell(x)(x)^sigma and V_K=sum_(B_K)w(m).
All sums below are nonnegative except the explicitly signed defects.

## Original seeds and every finite core

Let a=2^p<3. The identity
a^j=1+(a-1)sum_(i=1)^j a^(i-1) and divisor-layer counting show

```text
sum_(m in B_K) a^v3(m+1) = O(2^K).
```

Indeed each layer has at most 2^K/3^i+1 terms; the first part is a
geometric series with ratio a/3<1. Layers end at
i<=log_3(2^(K+1)), so the rounding contribution is
O(2^(p log_3(2) K))=O(2^K). Therefore, uniformly in K,

```text
V_K=O(2^(-3K/4)),
Z_K=sum_(m in B_K)w(m)m^(-sigma)=O(2^(-11K/10)).       (1)
```

Every original source visiting an endpoint x has
lambda_t(m)<=x/m by positive carry. A nonperiodic endpoint is visited
at most once by that source. At a periodic endpoint, its positive
ordinary cycle contains an odd z<=x, found by halving x until odd.
The cycle multiplier is the reciprocal of its positive carry and is
at most 3x/(3x+1)<1. Thus the complete sampled occupation at x is at
most its complete ordinary occupation, which is bounded by

```text
U_(sigma,K)(x)=Z_K x^sigma/[1-(3x/(3x+1))^sigma].      (2)
```

This is the positive-cycle argument of
[[theory/spine_potential/L8973_calendar_window_green_consumer/_index|the pointwise core payment]],
applied to the powered original source; the argument is included here.
It permits exits and re-entries and assumes no classification of cycles.
For fixed N0, both the core mass and
sum_(x<N0)(r_sigma(x)-1)_+ U_(sigma,K)(x) are O_N0(Z_K).

## Signed Cramer excess

Set phi=[2^(-sigma)+(3/2)^sigma]/2<1 by strict concavity, and
q(x)=phi^ell(x). For integer n>=0 define

```text
A_(K,n)=sum_(0<=g<n)e_(K,g),       B_(K,n)=e_(K,n).
```

The exact finite-support identity is

```text
H_sigma A_(K,n)=A_(K,n)-w 1_BK+B_(K,n).               (3)
```

Fix H0>=1 and N0=2^H0. Put

```text
delta_(K,g)=sum_(x>=N0)e_(K,g)(x)[r_sigma(x)-q(x)],
S_(K,n)=sum_(0<=g<n)delta_(K,g).
```

Pairing (3) with the constant function and splitting the core gives

```text
sum_(x>=N0)(1-q(x))A_(K,n)(x)
 =V_K-||B_(K,n)||_1
   +sum_(x<N0)(r_sigma(x)-1)A_(K,n)(x)+S_(K,n).       (4)
```

The outgoing boundary is nonnegative. By (2),

```text
(1-phi^H0) A_(K,n)([N0,infinity))
 <= V_K+C_N0 Z_K+S_(K,n).                            (5)
```

If sup_n S_(K,n)<=C V_K uniformly in K, (1), (2), (5) and monotone
convergence imply D_K=O(2^(-3K/4)), hence D finite and L529 through
the diagonal consumer. The stronger sum_g(delta_(K,g))_+<=C V_K
also suffices. These arithmetic bounds are open. At mere global
finiteness level, the positive-excess budget is equivalent to D finite:
if D is finite, its total absolute excess is bounded by two complete
mass sums; conversely (5) and the core payment apply. The useful
proposed information is the uniform original-band price, not that
renaming of the unresolved sum.

## Two-window signed and positive defects

Write E_(K,g)=||e_(K,g)||_1, c=(3/4)^sigma and
Delta_(K,g)=E_(K,g+2)-c E_(K,g). Finite reindexing yields, for n>=0,

```text
(1-c)sum_(0<=g<n)E_(K,g)
 =E_(K,0)+E_(K,1)-E_(K,n)-E_(K,n+1)
  +sum_(0<=g<n)Delta_(K,g).                          (6)
```

Both outgoing masses are retained. Once a finite source set has all
entered {1,2}, its defect is exactly zero; the full remaining mass is
[E_(K,g)+E_(K,g+1)]/(1-c). This observation is used only for source
sets whose entry is actually checked, not as an assumption about all
positive orbits.

Let Q_K=sum_g(Delta_(K,g))_+. Then

```text
D_K <= [V_K+E_(K,1)+Q_K]/(1-c).                      (7)
```

For K>=1, ell(m)=K on B_K and lambda_K(m)<=(3/2)^K. Hence

```text
E_(K,1)<=(3/2)^(sigma K)V_K=O(2^(-eta K)),
eta=3/4-(7/20)log_2(3/2)>0.                          (8)
```

The K=0 initial contribution is finite. Thus Q_K<=C V_K uniformly
would imply D_K=O(2^(-eta K)), D finite and L529. More generally any
summable Q_K bound suffices. A bound on sup_n sum_(g<n)Delta_(K,g)
works in (6) as well. Positive parts are taken after adding the
original sources at each generation, preserving their cancellation.

The inequality E_(K,g+2)<=rho E_(K,g) for fixed rho<1 and all g,
K>=K0 is another sufficient input if the finitely many lower original
bands are paid. For K0=12, the retained exact check follows every
source 1,...,4095 to {1,2}, in at most 17 windows, and its analytic
cycle pays the complete tail. The eventual drift bound is unproved.

At global finiteness level sum_K Q_K<infinity is again equivalent to
D finite, since Q_K<=sum_g E_(K,g+2). No proof of that finiteness,
of uniform Q_K pricing, or of the stronger full merged norm is hidden
in (6). Native minus has an expanding cycle, defeating (2) and the
needed defect bounds. Native five has phi_5(sigma)>1: convexity and
the positive derivative (1/2)log(5/4) at zero prove this for every
sigma>0. Thus the homogeneous Cramer margin is lost there. The
powered seed's crude first-window bound can still be summable for
five; it is not the original-v large-tail estimate.
