---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/signed_boundary/limits
desc: Native shadow bounds, finite schedule guards and exact limits of periodic, digit and completion repairs.
tags: []
sources: []
created: 2026-10-28T06:40:07Z
updated: 2026-10-28T06:40:07Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/signed_boundary/limits

***

All deductions below are author-recorded at their stated scope. No statement supplies a smaller source on one arbitrary fixed H1 orbit.

## Native within-precision shadow

For (a,c)=(3,1),(3,-1),(5,1), use Z=(a-2)x+c. Forward odd and even maps are aZ/2 and (Z+c)/2. Let a literal run start at Z0=2^d*m>0. A reverse side path from its ith point, beginning with E, and having e>=1 evens and S<=i odds has

```text
Z_u=2^e*(a/2)^(i-S)*Z0-c*K,
0<=K<=2^e-1.
```

Each reverse even contributes one to K; its later multipliers are 2 or 2/a. The counts of later evens are 0,...,e-1, proving the bound even for rational paths. For actual predecessors, integrality and the native source lattice are also required. For 3x+1 this gives u>=2^e*x0. For 3x-1 it gives u>=2^e*(x0-1)+1; for 5x+1 it gives u>=2^e*x0. The signed fixed point x=1 has Z0=0 and is outside the positive finite-depth hypothesis.

The first inverse odd needs at least two evens: after the first even the native value is not divisible by a. For 3x+1 every within-precision side value is at least 3x0+1. If e=1 then S=0 and the minimum is the even alternative at x1; otherwise u>=4x0. A bank immediately before the extra odd has z>=4x0, so its first extra root is at least (8x0-1)/3. None of these bounds controls further mixed continuation. [[theory/g1_tower/L3918_signed_boundary_contraction_families/_index|The paid boundary families]] supply literal counterexamples to that broader exclusion.

## Older carry in a repeated local cycle splice

For two consecutive preceding depths A,D separated by one even, their cores satisfy m2=(3^A*m+1)/2^(D+1). The local M=30 cycle splice of L3918 leaves X=B_D*m2+1, B_D=2^(2D+4), before its terminal odds. Its native coordinate is

```text
X+1=2*(2^(D+2)*3^A*m+2^(D+2)+1).
```

If r=v3(2^(D+2)+1)<A, its valuation is exactly r, independently of m. On the ramp D=A+1, A>=3, r=0 for even D and r=1+v3(D+2)<A for odd D. The latter follows from factoring a^3+1 and reducing the other odd factor modulo 9. The full source coefficient after k inverse odds is 2^(D+3)*(3/2)^A*(2/3)^k. For k<=A it exceeds one and its offset is positive; k>A is forbidden by the guard. Thus simply repeating that local splice cannot pay the whole ramp original. [[theory/g1_tower/L3919_finite_prefix_signed_boundary_compiler/_index|The whole-prefix compiler repairs the missing carry]], while retaining its separate fixed-source limitation.

## Formal gap precision and the shallow initial block

After an odd run, x_exit=3^d*m-1. A forward gap g of length ell and q odds satisfies

```text
F_g(x_exit)-F_g(-1)=3^(d+q)*m/2^ell.
```

Its ternary precision is at least d+q; it is not a loss of q. The ramp gap 0 has reference -1/2. The burst gap 010 has reference -1/8 and q=1. Thirty different finite prefixes of each schedule check these residues and literal parities; no infinite ordinary realizer is inferred.

For ramp blocks A_D=1^D0, D>=3, [[theory/g1_tower/L3909_deep_block_odd_budget_barrier/_index|L3909 excludes every smaller head with S<=s, at all clocks]]. A burst starting with B_3=111010 and continuing with B_D, D>=4, has the same S<=s conclusion. To see the extra initial case, process its suffix backwards into K_(112/115) as in that proof. Reversing the final shallow 10 of B_3 preserves the fact that the only intermediate j=0 state is (0,0); reversing its other even and three odds preserves j>=0 and b>=1-2^j after each matched odd. The exceptional even gives exactly the original post-even value. The post-even homogeneous factors of B_3 are 27/16 and 81/64, both above one, and all offsets are positive. No final upper-cone bound is needed because no earlier block remains. Thus every matching-cut head remains at least the original source. This does not extend the additional v3(n) odd budget to B_3.

Complete price-at-most-one all-cut comparisons for one through five windows and independent all-price, S<=s inverse comparisons for one through three windows check these scopes. The arbitrary-length conclusions use the cone proof, not extrapolation. No fewer-odd forcing follows just from these formal schedules, while mixed heads outside that budget remain allowed.

## Same-integer digit information is missing

The theorem interface of [[../library/stewart_1980_two_bases/_index|the two-base digit reference]] concerns one integer in two bases. A run instead gives two integers, 2^d*m and 3^d*m. With m=1 each has one nonzero digit in its own base for every d. With m=2^r-1 the binary nonzero count of 2^d*m is r independently of d. To apply a same-integer theorem to m needs upper information in both bases; applying it to an endpoint needs its cross-base expansion. Neither input follows from the run divisibility. The digit tests use d=4,16,64 and r=1,12,80. This is an interface rejection, not a new use or verification of the external theorem.

## Completion without a merger

Conditionally on [[theory/g1_tower/L3907_proper_completion_clock_spectrum/_index|L3907 and its reciprocal-tail premise]], Phi(Tx)=(3/2)Phi(x) at odd x and Phi(Tx)=Phi(x)/2 at even x. An odd window increases Phi; the good-window resource gives no upper bound contradicting that increase.

A positive depth multiplier H(x)=Phi(x)*f(d_x) cannot make every native edge nonincreasing by a depth-only algebraic estimate. The two odd edges from depth two give f(2)>=9f(0)/4; an even reset into depth two gives f(2)<=2f(0). The literal word 011 at 6,3,5,8 tests their incompatibility. Phi is not assigned to this convergent orbit: the failure is of the unconditional edge inequalities, and an H1-specific edge restriction would be another input.

The valid quantity kappa(x)=Phi(x)/(x+1) has ratio one across an odd edge and (x+1)/(x+2) across an even edge. Along a divergent ordinary trajectory the reciprocal-tail bound makes kappa tend to 1. It stays strictly above 1: there is always a later even, because an all-odd infinite tail would require a nonzero positive x+1 divisible by every power of two. Its infimum is unattained. Minimizing kappa is therefore not justified by its decrease; unlike the proper Phi order, this is not a well-founded consumer.

These alternative consumers leave exact missing inputs: same-integer cross-base information, or an attained/proper decreasing order. Neither repairs occupied-source admission by itself.
