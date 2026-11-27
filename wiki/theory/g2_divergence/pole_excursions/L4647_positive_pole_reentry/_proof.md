---
name: theory/g2_divergence/pole_excursions/L4647_positive_pole_reentry/_proof
title: "Paid positive-pole reentry and its witness-overlap law: proof"
desc: "Exact argument, ordinary guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T18:57:00Z"
updated: 2026-10-27T19:05:18Z
---

# Paid positive-pole reentry and its witness-overlap law: proof

***

## Exact endpoint equations and controls

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/notation|the original clock and affine conventions]]. [[theory/g2_divergence/pole_excursions/L4641_covering_burst_charge_counterexample/_index|L4641 supplies the actual 589-odd/338-zero excursion]] from (J,c)=(0,-208) to (0,707). At this latter pole the words

    input : 11000111010001001000101
    output: 11111111110000000000000

have length 23 and ten ones on each side. The exact affine coefficients send y+1=(x-707)/206 to y'+1=(x'+200)/206. Thus the terminal state is (0,-200). The retained residual recurrence reconstructs the same input bits from the output burst and its clearing. This is a guarded word identity; it does not assign these output bits to an arbitrary existing pair.

For a direct exact check, let C_in,C_out be the affine carries of the two words and M=3^10/2^23. The coefficient equation is

    -M*(707+206) + (206*C_out-C_in)/2^23 - 200+206 = 0.   (1)

The carries are computed by C_(i+1)=3*C_i+2^i at a one and C_(i+1)=C_i at a zero. This proves the identity for every value satisfying the actual guards, not just one signed construction point. The unchanged word equation has nonzero constant residuals

    3x-1: -3580089/864026624,
    5x+1: -4107117667/864026624,

with zero linear residual in both cases. The shared evidence recomputes the residuals from the words. Transport alone is not the source of contraction.

## A closed family and its exact overlap restriction

[[theory/g2_divergence/pole_excursions/L4640_complete_boundary_replenishment/_index|L4640's R(q)]] goes from (0,-200) to (0,-208), with length 57+11q and common weight 27+7q. Therefore the composition

    (589 ones,338 zeros), (10 ones,13 zeros), R(q)

returns from (0,-208) to itself with

    L(q)=1007+11q,     O_n(q)=O_m(q)=626+7q.           (2)

Its multiplier increases strictly with q, because adding one common U multiplies it by 2187/2048>1. Integer comparisons at q=156 and q=157 show that it expands exactly for q>=157.

Consider a future consisting solely of these words, with q allowed to vary. Every long output run has length 589 and the other runs have length at most ten. The gap from the end of one long run to the next is g=418+11q. More remote long runs cannot dominate the next one because their witness heights are the same and their offsets larger. Short runs have witness heights at most 30, below the threshold 60.

[[theory/g2_divergence/pole_excursions/L4642_positive_pole_endpoint_charge/_index|L4642's exact overlap calculation]] says that the current run and next 589-run cover the preceding run and intervening gap at threshold W=60 precisely when

    1767-2g >= 60+2*floor(59/3)=98.                  (3)

The current run is long enough to contain the crossing point; if the right-hand witness is negative, an uncovered cut is immediate. Substitution gives q<=37. This is an exact criterion in this specified future language. Witnesses outside the language, especially a longer next burst, are not covered by it.

Thus a concatenation with full depth at least 60 at all cuts must have every q<=37. All its complete multipliers are at most

    rho = 3^885/2^1414 < 1.

One fixed entry with multiplier B_0<infinity cannot pay infinitely many such returns while retaining P_n>=1: after N returns P_n<=B_0*rho^N. This is a restricted conditional charge theorem, not an occurrence theorem. This language already has uniformly bounded odd runs and hence bounded full depth; it is not an output-H1 construction.

For a finite check of the boundary, the periodic-word minima are 71 at q=37, 57 at q=38, and 0 at q=157. Two copies suffice to compute these formal minima, since later witnesses have height at most 1767 and occur too far away to dominate the first copy. These formal checks construct no infinite ordinary source.

## A paid ordinary reentry defeating raw valley descent

The equal-length burst restriction in (3) is essential. Take the original prefix and R0 with initial padding p=1448; append Q72, the 589/338 burst, the 23-step bridge, and R128. At the recovered pole -208 use a 1250-odd burst followed by 834 zeros to pole -205. Finally follow the signed -205 shadow for 590 bits, flip the next bit and append one, forcing a last odd output run of exact length 589. The unique positive binary lift with the original residue n=6 modulo 103 specifies one fixed original pair.

The source has bit length 23046, and the first -208 entrance is at output clock 17064. There are successive full-depth minima at

    a=18483,  b=21558,
    b-a=3075,  O_n(b+36)-O_n(a+36)=1962,
    J_a=193,  J_b=413,
    D_m(a)=D_m(b)=60,
    D_n(a+36)=D_n(b+36)=4.

At every intervening cut D_m>=60 and D_n<=24. Yet

    Delta log2(P_n) = 1962log2(3)-3075 > 34,

because 3^1962>2^3109. Any correction depending only on endpoint output depth cancels as well. Hence raw multiplier descent between all such minima, including that endpoint-depth-only correction, is false.

[[theory/g2_divergence/pole_excursions/L4646_full_depth_charge_counterexamples/_index|L4646's finite full-future certificate]] verifies these exact envelopes without a convergence assumption. The replay checks that both cuts are minima and that there is no intervening minimum. It also checks the unchanged original n,m, 0<m<n, every displayed input prefix multiplier at least one, all literal guards and K_m<(n+1)/10 at all displayed cleared boundaries. The cap at a later boundary pays the whole interval by monotonicity.

The later c=-205 clearing boundary itself has input full depth 1700. The claim concerns the displayed interval, not an all-time shallow input hypothesis. Its later witnesses have already been included when computing the depth four at both minima. This example also does not refute every charge involving J: its Delta J=220 can contribute a compensating term. The separate two-witness incompatibility in L4646 addresses the specified fixed-depth-coefficient family.

## What remains unproved

The new return has exact endpoint equations, unchanged-map controls and one paid original positive realization with its complete prefixes. A catalogue of such words supplies no occurrence theorem on the hypothetical divergent source. The tested overlap law explains the remaining mechanism: a longer later witness can mask the shallow region that an expanding bounded-burst return would create. A global proof would have to bound repeated transfers to longer actual witnesses using the same original residual and original growth, while the target supplies only cofinal shallow input cuts. No such cumulative estimate, cofinal bounded-J selection, or original acquisition theorem is proved here.
