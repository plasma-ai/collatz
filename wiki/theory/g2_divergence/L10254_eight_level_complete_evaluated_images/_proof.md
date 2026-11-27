---
name: theory/g2_divergence/L10254_eight_level_complete_evaluated_images/_proof
title: Proof of L10254
desc: |
  Uniform necessary inclusion and exact polynomial certificates for eight complete images.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L10254

***

**Verification.** Author-recorded proof with retained exact integer
certificates; no independent review or Lean verification. The certificate
check proves polynomial identities for all source lifts at the eight stated
levels. It is not an induction over all levels.

Use [[theory/g2_divergence/L10253_uniform_paid_four_zero_sections/_index|L10253's prefix model and cylinder parameter]],
put p=4^r and y=2+2p*ell, and allow any actual continuation.

## Necessary inclusion for every level

For every j>=0, a_(j+4) is divisible by9 because the first four
letters are ECEC. Every E_(j+4) is even, because the first deposit
is at position1 and every subsequent deposit is a multiple of2.
Hence every output pair has9|A and2|B.

Let q_j=P_j(y)=2^j y_j and compare with the infinite all-EC shadow.
The shadow has

    q_(2k)=3^k(y-2)+2*4^k,
    q_(2k+1)=3^(k+1)(y-2)+6*4^k,

and therefore q_(j+4)=7q_(j+2)-12q_j. The actual and shadow words
agree through time2r+1. After that time both evaluated sequences are
divisible by2p: for the actual sequence this uses ordinary integrality,
and for the shadow it follows from y-2 divisible by2p and the formulas.
Thus the recurrence holds modulo2p at every index of the actual sequence.
Summing against c_j gives

    F4(y)=7F2(y)-12F0(y)=0 modulo2p.

This proves the inclusion for arbitrary support and all future branches.
Since y=2 modulo2p, the resulting lattice has basis

    (9p,0), (9h_r,2), h_r=-9^(-1) modulo p.          (1)

Indeed writing A=9a,B=2b leaves9a+b=0 modulo p, so
a=h_r*b modulo p.

## Reverse inclusion on eight whole cylinders

For r=3,...,10 set N=2r+6. Compute the prefix pair (a_N,E_N) of
W=(EC)^r(EEC)^2 and its least cylinder residue

    y0=-E_N*a_N^(-1) modulo2^N.

Every actual source in this cylinder is y=y0+2^N*k. For each of the
two basis vectors in (1), the retained certificate supplies nine integer
coefficient polynomials c_j(k), of degree at most two, at positions

    0,1,2,3,2r-2,2r-1,2r,2r+1,2r+2.

All remaining coefficients are zero. The asset contains the three
integer coefficient arrays for each of its sixteen rows. The checker
recomputes the exact prefix pairs and verifies every coefficient in

    sum_j c_j(k)*(a_(j+i)*(y0+2^N*k)+E_(j+i))=0,
                                               i=0,1,2,3,
    sum_j c_j(k)*(a_(j+4),E_(j+4))=target.            (2)

The first four polynomials have degree at most three and the last two
at most two. Vanishing of every integer coefficient proves (2) for
ALL integer k. Each basis vector is therefore in the evaluated image.
Their integer combinations fill (1), proving equality. All rows have
support at most2r+2, so zero-padding proves the result for every larger
support and every actual continuation.

Every leading prefix coefficient is odd. Hence the initial leading
coefficient and final A have the same parity, making A odd precisely the
genuine-row restriction. The first nonzero failure condition is Ay+B!=0.

The asset and its exact checker are in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/evidence/_index|the evidence owner]].
The search that produced the rows is not part of the proof: replay of
(2) is sufficient. The certificate set covers exactly r=3,...,10 and
both required targets. Corrupting any polynomial coefficient can fail
the displayed identities even when some numerical source samples pass.

The proof leaves the uniform reverse inclusion for arbitrary r open.
The coefficients can be large; scalar1 existence does not imply a
cheap lift. [[theory/g2_divergence/L10255_bounded_scalar_quadratic_price/_index|The bounded-scalar price theorem]]
shows why growing numerical content can lower the price order even
when the full evaluated image is already known.
