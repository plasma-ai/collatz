---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_selection/selection_boundary
title: Exact boundaries of numerator selection
desc: |
  Binary three-run words forbid every coefficientwise nonnegative
  contact numerator. A small nonbinary perturbation defeats even
  the prefix cone while preserving the reciprocal norm bound.
tags: []
sources: []
created: 2026-10-21T08:54:50Z
updated: 2026-10-21T08:54:50Z
---

# Exact boundaries of numerator selection

***

These author-recorded controls by Plasma AI test two proposed
suppliers for the [numerator certificate](_index.md).
Their failed hypotheses are stronger or broader than the
commissioned binary relative-width statement.

## Nonnegative coefficients are too restrictive

Let M>=64, L=floor(5M/8), h=ceil((M-1)/3), and use the
binary word 0^h 1^h 0^(M-1-2h). Write

```text
G_*=1+2^h z^h,
P_*=(1-2z)G_*+z^(h+1),
Q_*=(1-z)(1-2z)G_*.
```

The exact identity and coprimality proof in
[[theory/g1_tower/L752_three_run_relative_rows/_proof|L752,
Sections 1-3]] give order-M contact and

```text
max(deg P_*,deg Q_*)=h+2, h+2+L<M.
```

For any competing degree-at-most-L contact pair (P,Q),
the determinant QP_*-PQ_* vanishes to order M and has
degree below M. It is zero. Thus every nonzero numerator
has P_* as a polynomial factor over the real numbers,
with arbitrary leading valuation allowed.

But P_*(0)=1 and P_*(1)=-2^h. It has a positive real
zero, whereas a nonzero polynomial with nonnegative coefficients
is positive at every positive point. Hence no admissible
numerator is coefficientwise nonnegative, at any height.
Common-factor removal leaves the primitive numerator P_*,
so it does not repair this restriction.

The displayed pair still has height at most 3*2^h, and
Q_*(q)/N(Q_*)>=1/16 for 0<q<=1/4. Its denominator
lies in C_7 and therefore its numerator does too.
The appropriate replacement is the prefix condition, not the
coefficientwise condition. This failure does not defeat relative
escape or the prefix supplier.

## The reciprocal bound alone does not force membership

The positive-ratio relaxation of the prefix supplier is false,
even with cheap primitive rows. Fix M>=64 and put

```text
L=floor(5M/8), T=2^(4M+10),
delta=1/T, rho=1/8, sigma=1/8-delta,
u=2^(4M+7)-1, v=2^(4M+10), sigma=u/v,
H(z)=(1-8z)/[(1-z)(1-z/sigma)].
```

Write H=sum c_n z^n. Its coefficients are

```text
c_n=1-B+B sigma^(-n),
B=(rho-sigma)/[rho(1-sigma)].
```

Here 0<B<16delta and 1/9<sigma<1/8. Consequently,
for 0<=n<=M-1,

```text
1<=c_n<1+16delta*16^(M-1)=1+2^(-10)<2,
1<=c_(n+1)/c_n<2   (n<M-1).
```

The first ratio lies strictly between 1 and 2, so this is
explicitly not a binary word. Its finite prefix satisfies every
hypothesis of the reciprocal bound and norm comparison.

The integer pair

```text
P_0=u(1-8z), Q_0=(1-z)(u-vz)
```

is coprime, has joint content one, and has height
u+v<2^(4M+11)<2^(5M). It represents H exactly.
Since L+2<M, every competing degree-at-most-L order-M
contact pair has the same rational function, by the determinant
argument above. Every nonzero numerator therefore vanishes at rho.

Evaluation at rho=1/8 is strictly positive on every C_7
generator: rho^j(1-7rho)>0 and rho^L>0.
It is an exact annihilator of the full numerator contact space.
Thus that entire space, even before a height restriction, misses
C_7 except at zero.

This control decides the attempted use of the reciprocal growth
bound and positive ratios alone: they cannot imply affordable
prefix membership. A replacement must use the literal binary
transitions, not only (3)-(4) of the reciprocal calculation.
The example has a nonzero affordable relative row at the band's
endpoint: Q_0(251/2000)=-(1749/2000)(v/2000+1), whereas
N(Q_0)=15v/16-3/2. Their absolute ratio exceeds 1/3000,
and the remainder factor is below 1/3000 for M>=64.
Failure of this selector is not failure of the required relative
inequality.

## Composition and the remaining obligation

The numerator certificate uses contact. Its inverse-coordinate
image is not an unconditional positive-evaluation cone. For
c_1=2, the image of P=z^(L-1)(1-7z) under
Q=(PG)_(<=L) is z^(L-1)(1-9z), which is negative
throughout the chosen q band. This pair lacks the necessary
contact. It cannot refute the certificate, but it prevents
treating its numerator cone as a pointwise positive denominator
cone before imposing contact.

In particular, adding the Bernstein cone to that inverse image
requires a separate argument. The two sufficient tests are retained
separately. No closure of their unrestricted sum is assumed.

The direct reciprocal system still owes a nonzero nonnegative
integer solution at height D^(M/4)exp(O(M)), or a good direction
inside the span of actual rows at that price. Entrywise bounds on
g_n do not pay integer cofactors, and full-kernel separation does
not remove the additional annihilators of the affordable span.
The binary overlap and its total height price are the next deciding
obligations. No finite recurrence census or independent root
classification is a premise of these results.
