---
name: theory/g1_tower/L12579_positive_cone_normal_updates/_proof
title: Positive cone normal-order updates — proof
desc: |
  Positivity, the exact restricted recurrence, the positive seed, and an ordinary finite-source counterexample to pointwise equivalence.
tags: []
sources: []
created: 2026-10-30T04:44:00Z
updated: 2026-10-30T04:44:00Z
---

# Positive cone normal-order updates — proof

***

Put rho=2/3, d=m-1 and N=2m-2. The lattice Lambda_m consists of
A=P0+P1 X+P2 X^2 in Z[z,X] with degrees at most (m-1,m-2,m-2) and
A(z,F)=O(z^N). Its full weighted norm is

    ||A||_w=sum_(j=0,1,2) sum_a |P_j[a]| rho^a.

Write q_A(X)=A(rho,X)=a0+a1 X+a2 X^2. The fixed cone is

    Q_+={q: a0>=0, a1<=0, a2>=0, (a0,a1,a2)!=0}.

For every C>0, all three terms of
q_A(-C)=a0+(-a1)C+a2 C^2 are nonnegative, and one is positive. Also

    0<q_A(-C)<=max(1,C^2)(a0-a1+a2)
                         <=max(1,C^2)||A||_w.

The last inequality is the coefficient triangle inequality at rho. It retains
the full original norm. A small point image alone does not bound that norm.
No series identity at the source is needed for this sign argument. The
ordinary integer consumer additionally requires the unchanged integer C and
F(rho)=-C in Q_2.

## The exact restricted recurrence

Let K_m be the entire extra-contact sublattice of Lambda_m, imposing
[z^N]A(z,F)=0. Define mu_m^Q as the least norm over forms in Lambda_m with
q_A in Q_+, and mu_m^{Q,+} as the corresponding minimum in K_m. Let
nu_(m+1)^Q be the least norm over forms in Lambda_(m+1) with nonzero
constant head (P1(0),P2(0)) and q_A in Q_+. Empty minima are infinity.
Nonempty minima are attained because a bounded weighted coefficient box
contains only finitely many integer arrays.

[[theory/g1_tower/L12570_normal_order_replenishment/_index|The full head partition]] identifies the zero-head part of Lambda_(m+1) exactly with z K_m. For B in K_m,

    q_(zB)=rho q_B,    ||zB||_w=rho||B||_w.

Multiplication by rho>0 preserves Q_+ in both directions. Partitioning by
zero and nonzero head therefore gives, with infinity retained,

    mu_(m+1)^Q=min(rho mu_m^{Q,+},nu_(m+1)^Q).

This is an equality of full integral optimization problems. It implies no
bound for either term and does not assume that a cone form exists at every
order. An absent class may be replenished by a later nonzero head.

## The positive seed

Suppose the coefficients of F are nonnegative. Put P=F_<m-1 and M=P(rho).
The square S=(X-P)^2 has contact N and point coefficients (M^2,-2M,1),
so q_S belongs to Q_+. It has the full price (1+M)^2 and old caps
(2m-3,m-2,0), before the complete cap-rebalancing operation. Cone membership
makes no assertion that it survives the cap exchanges at an affordable price.

## Strictness at an ordinary finite source

Take x0=4098, C=x0+1=4099, m=4 and N=6. The start is congruent to 2
modulo 2^12, so its first twelve shortcut parity letters agree with the
cycle starting at 2. The complete coefficients through odd index five are
c_k=2^k. Thus F agrees modulo z^6 with F_cyc=1/(1-2z).

For any native A the polynomial

    (1-2z)^2 A(z,F_cyc)
      =(1-2z)^2 P0+(1-2z)P1+P2

has degree at most five and order at least six. It is zero. Evaluating at
rho gives q_A(-3)=0. A nonzero q_A in Q_+ cannot vanish at a negative real
argument, so the entire cone is absent.

Nevertheless A=(1-2z)X-1 is native for this finite prefix. It has full norm
1+1+2rho=10/3 and

    I_4(A)=3^3 A(rho,-4099)=9*2^12!=0.

The same positive integer C is used for both assertions. This is a finite
counterexample to pointwise equivalence, not an infinite H1 counterexample.
The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|exact replay]] reconstructs the ordinary prefix and the entire point-image root.

The argument is self-contained apart from the stated normal-order partition
and is author-recorded.
