---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/lattice_scope
title: Two return forms and the positive-cone height
desc: |
  Full evaluated seed-lattice saturation and its rational positive-cone exception leave structural selection open.
tags: []
sources: []
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# Two return forms and the positive-cone height

***

This is an author-recorded scope calculation. The complete evaluated
lattice is also available through
[[theory/g2_divergence/L1015_order_image_odd_saturation/_index|L1015's order-image odd saturation]]
and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/joint_images|joint-image analysis]].
The two-adjacent-return presentation below requires no new general
joint-image theorem. It makes explicit why evaluated span alone cannot
force an unbounded surplus at a positive integer.

## Two adjacent return forms


**Standing: proved.** For a length-M prefix containing both bits, let j
be its last bit change, so bits j and j+1 differ and bits j+1,...,M-1
are constant. Write its prefix vector pi_j=$3^O_j,E_j$. The raw
one-step form U at j is pi_j for bit one, and
$-3^O_j,2^j-E_j$ for bit zero. Let V be the corresponding raw one-step
form at j+1. Set

    U'=2^(M-j-1) U.

U' is known to precision M. The terminal constant run shows that V
also has precision M. Direct calculation gives

    |det(U',V)|=2^M 3^O_j.                                (13.1)

Let r_M be the unique shifted-seed residue of the prefix and put

    Lambda_M={(A,B) in Z^2: A r_M+B=0 modulo 2^M}.

The module Gamma=Z U'+Z V is contained in Lambda_M and has index 3^O_j
there. Therefore

    Gamma[1/3] intersect Z^2 = Lambda_M.                   (13.2)

This uses explicit full evaluated normalization; it makes no claim
that the integral combination coefficients or polynomial lifts are
small. Merely enlarging the span of available return forms after this
saturation cannot enlarge the evaluated lattice beyond Lambda_M.

## Positive-cone minima identify the precise rational exception

Define H_M(nu) as the least A+B among nonzero A,B>=0 with
A nu+B=0 modulo 2^M. This cone avoids a positive rational root
automatically. An elementary lattice calculation proves:

* If nu=p/q>0 in lowest terms, q odd, then
  H_M/2^M tends to 1/max(p,q).
* If nu is rational and nonpositive, H_M is bounded: $q,-p$ is allowed.
* If nu is irrational in Z_2, H_M/2^M tends to zero.

For the first item, pA+qB is a positive multiple of N=2^M, so
N<=max(p,q)$A+B$. Conversely, solve pA+qB=N with the coefficient of the
smaller weight bounded by max(p,q)-1. For N large this gives a
nonnegative solution and

    N/max(p,q) <= H_M <= N/max(p,q)+max(p,q).

For an integer z_0>=1 and N>z_0^2 the exact formula is

    H_M=floor(N/z_0)+(N modulo z_0).                       (13.3)

Indeed the minimum solution to A z_0+B=N has that height, and a
solution evaluating to kN with k>=2 is then larger.

For the irrational item, let u be a shortest Euclidean vector of
Lambda_M, of length R. It is primitive in this lattice and extends
to a basis u,v. Shift v along u until its parallel component has size
at most R/2. Shortestness of u implies

    R^2 <= 2N/sqrt(3).

If u or -u is in the nonnegative cone, H_M<=sqrt(2)R. Otherwise,
after swapping coordinates and choosing orientation, write u=$a,-b$
with a>=b>0 and det(u,v)=N. Shift v along u so 0<=v_x<a. Since
ab<=R^2/2<N, its other coordinate is

    v_y=(N-b v_x)/a>0.

This supplies H_M<=R+sqrt(2)N/R. Finally R tends to infinity for an
irrational nu: otherwise nested lattices have a repeated bounded
nonzero integer vector at arbitrarily high precision, hence A nu+B=0
exactly, making nu rational. The displayed bounds prove H_M/N->0.

A minimizing cone pair has no common odd divisor. If it has common
factor 2^e, primitive division loses exactly e guaranteed precision
bits and e height bits. The surplus M-log_2 H_M is therefore unchanged.
The assertion concerns the evaluated primitive budget, not a free
even normalization.

**Implication for the repair.** At a fixed positive integer z_0,
(13.3) makes the best cone surplus tend to log_2 z_0. Full saturation,
even with infinitely many returns available, supplies no unbounded
surplus at that seed. At an irrational seed it does, but no argument
here makes an arbitrary divergent integer history irrational. Replacing
the occurrence question with that assertion simply restates the
contradiction to be proved. This calculation is a scope check, not a
new whole-target result or a confirmed keystone.


## Finite checks and controls

The evidence computes the cone minimum exactly by Euclidean floor sums and
checks all 126 residues at precisions one through six against brute force.
It checks the module determinant at cuts $12,24,48,96,160$ for shifted
seeds $28$ in $3x+1$, $4$ in $3x-1$, and $4$ in $5x+1$.
The quinary one-branch factor three is divided out before five-saturation.
Positive rational controls $28,17/5,1/7$ obey the stated bounds; the
nonpositive controls $-8/11,0$ retain their null forms. Finite Thue-Morse
prefixes through precision 1024 are calibration, not an irrationality proof.

No small integral combination or polynomial lift coefficients are asserted.
Even a complete module of evaluated forms does not select the needed small
nonzero direction on an arbitrary integer history.
