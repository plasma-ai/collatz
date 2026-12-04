---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/affine_quotient_selection
title: "Affine window images and source-specific zero lines"
desc: "Saturated deflation removes source-free zeros with polynomial cost; exact quotient selection retains lift costs and the open actual-source escape problem."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# Affine window images and source-specific zero lines

***

The target is convergence through positive transport on every original
integer. The complete positive exit estimate remains open. The present
construction concerns the balanced-pair grammar on one unchanged original,
with n, R=n+1, m=(3n+11)/4 and mass 4/R^2 retained.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_selection|The window sketch supplies the native recurrence, earlier selectors and all-source context]].
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/three_place_constraints|The two-endpoint calculation explains why the past and future heights cannot be counted independently]].

## The available exact constructions

Use A=3^40, B=2^63, M=A-B, d=3^19, c0=8d+2^33,
rho=A/B, Y_i=M y_i+c0 and
B Y_(i+1)=A Y_i+Md epsilon_i. The source bound is
Y_i+d<=rho^i(Y_0+d), with Y_0+d<7MR.

[[theory/models_computation/sparse_transport/L8079_prescribed_past_residue_coset/_index|L8079 constructs a full integral-kernel coset with exact nonzero past residue]].
At offset t and width w it prescribes v3(Z_t)=h=40t-1.
Its complete lattice basis and reverse carries are constructive; its
covering radius is not uniformly estimated. It would exclude the original
only when

    63w+h log_2 3-(t+D)log_2 rho-log_2 H
       > log_2(Y_0+d).                                  (1)

The fixed period-p case at width p-1 forces H>=3^(40t-20),
so merely increasing past depth has no growing ternary gain there.

[[theory/models_computation/sparse_transport/L8080_saturated_window_deflation/_index|L8080 identifies the full source-independent zero lattice]].
For c with N coefficients, D=N-1, define

    U(c)=sum c_m A^m B^(D-m),
    V(c)=sum c_m sum_(j<m) A^(m-1-j)B^(D-m+j)epsilon_(t+j).

Then B^D Z_t=U(c)Y_t+Md V(c). The affine image Phi=(U,V)
has rank at most two, and its exact kernel is
(BX-A)K(N-1,w+1,t). The map is an equality of saturated integer
lattices. It removes exact zeros independent of the chosen source,
not all evaluated zeros.

[[theory/models_computation/sparse_transport/L8081_quotient_coset_lift_bounds/_index|L8081 selects in that at-most-two-dimensional quotient and pays the complete integer lift]].
If delta is the exact projected distance to the prescribed coset
and R_E is the Gram--Schmidt cover of its exact-zero lattice, then

    ceil(delta) <= min_coset ||c||_1,
    ||c_selected||_1 <= ceil sqrt(N(delta^2+R_E^2)).       (2)

The source height in (1) is still charged. Projected distance and
integer lift cost are separate; replacing either by a geometric mean
determinant is unjustified.

## Finite cost bounds on unchanged originals

The four complete originals have pair lengths 60,60,60,59 and R
bitlengths 3928,3925,3928,3864. All cases below use these same originals.
All exact source-paid margins are nonpositive.

Twenty saturated-kernel checks give nineteen rank-two affine images
and one rank-one image: Thue--Morse at t=16,w=12,N=24.
The latter has full kernel rank 12 and exact-zero rank 11. Full
affine rank two must not be assumed for each finite window.

The exact quotient distance gives bounds on EVERY representative in
the specified residue coset. Entries are bitlengths of exact integers.

| Original code | w,t | Rank | Lower bound on every H | Constructed H | Upper bound for this target |
| --- | --- | --- | --- | --- | --- |
| random | 8,12 | 2 | 173 | 175 | 175 |
| random | 8,16 | 2 | 301 | 303 | 303 |
| random | 8,24 | 2 | 553 | 555 | 555 |
| random | 8,32 | 2 | 808 | 809 | 810 |
| Thue--Morse | 8,16 | 2 | 288 | 290 | 290 |
| Thue--Morse | 12,16 | 1 | 284 | 286 | 286 |
| increasing runs | 8,16 | 2 | 286 | 287 | 288 |
| negative-2/3 code | 8,16 | 2 | 221 | 223 | 223 |

These particular high costs are not explained away by a bad lattice
reduction. They do not give an asymptotic lower bound as t,w grow.
A closest projected point need not have the least full norm: for the
negative-2/3 case w=8,t=12, the quotient construction gives a 66-bit
witness while another full-lattice rounding gives 36 bits. Its 68-bit
uniform cover is nevertheless substantially sharper than the other
basis's 382-bit cover.

The same-constant enlarged-alphabet control has lower bounds of
468,657,909,1413 bits at w=8 and t=1,4,8,16. Its correct source cap is
Y_0+d(B-1). The period-seven binary control at w=6 has lower bounds
33,223,477,984 at those depths. Neither yields an unpaid exclusion.

## A polynomial repair and its remaining source line

L8080's pigeonhole construction gives a nonzero relation in K(2w,w,t)
with norm at most 4w^2. Dividing out source-independent zero factors
terminates at a relation c' with

    c' in K(2w-s,w+s,t), Phi(c')!=0,
    ||c'||_1<=4w^2/M^s, M^s<=4w^2.                      (3)

No additional digits are required. For t>=1, v_t=Y_t/d is integral
and gcd(v_t,M)=1. Actual vanishing is the different condition

    Phi(c')=k(M,-v_t), k in Z.                          (4)

Deflation eliminates k=0 only. If the forms (3) avoid (4) at unbounded
w for one fixed positive original and fixed t, their source-paid budget is

    (63-2log_2 rho)w-log_2(4w^2)
    -(t-1)log_2 rho-log_2(Y_0+d)
    +s(63+log_2 rho+log_2 M),

which tends to infinity. Thus escape from (4) would supply restricted
pair extinction; its uniform occurrence is unproved.

At (w,t)=(8,1),(12,4),(16,8), all twelve native short-relation pools
have two independent affine image directions. Deliberate multiplication
by (BX-A)^3 and subsequent exact division recovers the original vectors
with norms 5,7,12; 2,4,2; 2,2,2; and 4,8,10. Their evaluations are
nonzero, but the full source margins remain nonpositive.

## A primitive image can still vanish

The same constants with digits in {0,...,B-1} give an infinite positive
integer control: start y_0=1 and choose

    epsilon_i=-(A y_i+c0)d^(-1) mod B,
    y_(i+1)=(A y_i+c0+d epsilon_i)/B.

At t=1,w=8,N=16 the exact relation

    c=(1,0,-1,-1,1,0,...,0), ||c||_1=4

has Z_t=0 but Phi(c)!=0. Its normalized source is
v_t=1495432309925942802. It lies on (4), so the deflation repair
cannot remove it. A width-12 example has norm six.

For these two finite kernels the full affine image has rank two.
Every vector up to the tested alphabet-adjusted polynomial budget
E N^2 evaluates to zero: the exact strict inequality

    E N^2 A^(t+N-1)(Y_0+d(B-1)) < B^(w+t+N-1)

combines with B^w|Z_t. The selected short pools have image rank one.
This rules out deducing affordable image rank two from qualitative
rank two, positivity and integrality alone. It does not refute a
literal binary theorem on an unchanged actual source.

## The remaining attempt

[[theory/models_computation/sparse_transport/L8078_actual_detecting_kernel_rate/_index|L8078 retains the open all-height detecting rate]].
One sufficient repair is to find, at unbounded widths on the same
actual binary source, two independent affordable affine images after
source-independent deflation. They cannot both lie on (4). A
one-dimensional short image can instead work if it is proved to avoid
that particular source line. The finite native pools and the exact
enlarged-alphabet counterexample are first tests of this distinction.

A second construction adapts both width and past depth and bounds
delta and R_E in (2) so that (1) eventually holds. Neither the
covering-radius rate nor short-image escape is established. Native
binary compatibility is the missing input, not the existence of a
full integral kernel or one nonzero primitive affine image.

Even qualitative pair extinction would not pay all resets, positive
exits and unequal-time mergers. The full transport still retains each
original atom; the 3x-1 cycles through 5 and (17,41), the 5x+1 cycles
through 13 and (17,27), and an infinite ray retain their respective
quadratic and linear energy obstructions.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients/_index|The rerunnable evidence preserves exact source reconstruction, lattice lifts and the counterexample]].

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_propagation|The propagation analysis gives signed finite-height stopping, primitive carry costs, rational-rank saturation and content-aware gluing while retaining the open actual-source rate]].
