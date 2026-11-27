---
name: theory/g2_divergence/L4917_double_zero_exit_circuit_repair/_proof
title: Proof of L4917
desc: |
  Complete author argument with explicit scope, original prices and finite controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L4917

***

**Standing.** Author-recorded arguments and finite exact checks, without independent review or Lean verification. The sourcewise L528 supplier remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|The evidence page states the computational scope]].

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|the unweighted prefix model]]; all prices refer to the original coefficients.

Use the actual return parameters and lift (P8) in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/first_return|the first-return construction]].

## Complete double-zero aggregates

In the C-only long-run slice a second evaluated zero requires

    rho=(2w-1)t, c=(w-1)t, t odd.                      (P16)

Its price is at least Rw(2w-1)|t|, of order w^2. For the WHOLE
window, a double-zero row instead has the necessary and sufficient
aggregate parameterization

    S=2^K l, l=(w-1)t-bc,
    s=2(2^K-1)l+(2w-1)t, t odd.                       (P17)

To derive it, put F_1(y)=0 in (P4), reduce modulo w-1, and retain
s-S divisible by b. Conversely the remaining C sum and moment can be
solved at the first two C columns; the E aggregate has an integer lift.
These parameters do NOT fix F_2: internal formal relations remain.
Every double-zero row obeys

    B>=min(2^K/3^(e-1), Rw(2w-1)).                     (P18)

There are 35,000 exact parameter checks. One nonzero-head control,
y=52,e=2,K=2,w=30, has row (0,-200,-14040,13980,7), two zeros,
price 28227, full output content 171 and Q(F_2)=4096/3415>1.

## Exact first failure of one specified row

Take t=1 in (P16) and exactly the lift (P8). Let r=v2(w).
Its first failure is F_2. After the FULL original-source pullback:

| Exit case | Exact output or quality |
|---|---|
| K>=3,r>=2 | F_2=-M*(b(2w-3),-2^e(2w-3)+3*2^k(w-1)); Q<1 |
| K>=3,r=1 | F_2=-(bU,-2^e U+2^k V), U=8w^2-12w+3, V=(w-1)(12w-5); Q<4/(w-1) |
| K=2,r>=2 | F_2=-M^2 P_k: exactly the ordinary primitive prefix |
| K=2,r=1 | F_2=-(bU,2^e V), U=16w^2-18w+3, V=48w^2-62w+17; full gcd1 and Q<1 |

For the first case divide the FORMAL factor M. Remaining non-three content
is one and three-content divides w, so 2^r*g<=w. The positive local
constant coefficient gives

    Q<=2w/(3(w-1)-2^(-K)(2w-3))<1.

In the second case gcd(U,V) divides11 and the extra three-part divides
2w-1; its precision is T+k+1. This gives Q<4/(w-1).
In the last case gcd(U,V)=1 and V is a three-adic unit, including after
pullback. Its dyadic evaluation factor is at most 8w^2-5w-2<V/4.
The third case is an exact formal reduction to P_(T+k), not a theorem
excluding every DIV-conditioned use of that prefix. There are 861 full
pullback checks. These exclusions concern only the SPECIFIED row.

## A formal zero circuit repairs that selected failure

For K>=3 the circuit

    D2=-2e_(k-3)+3e_(k-2)-e_(k-1)

has F_0(D2)=F_1(D2)=0 as polynomials, price6, and

    F_2(D2)=(-2b,2^(e+1)-2^k).                         (P19)

On the ONE source y=38, e=1,K=3,w=8, add -464D2 to the specified
row. The exact result is

    c=(0,1392,-1624,240,7), price 3263,
    F_0=(45,-1710), F_1=(87,-3306), F_2=(1653,-3422).

Both earlier evaluations vanish. The output content is 29 and its
evaluation is 29*2^11, so its primitive row is (57,-118) and
Q=2048/175. The table cannot be extended to all preimages even with
the same initial polynomial and window. This repair pays its full price;
it is not a DIV witness.
