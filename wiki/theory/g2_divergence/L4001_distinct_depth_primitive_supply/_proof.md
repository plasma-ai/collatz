---
name: theory/g2_divergence/L4001_distinct_depth_primitive_supply/_proof
title: Primitive supply for four distinct linear depths — proof
desc: |
  Complete author-recorded proof of L4001, with its precise scope.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# Primitive supply for four distinct linear depths — proof

***

**Verification record.** Author-recorded proof; no independent review.
The finite checks and their limitations are specified in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|evidence contract]].

Paths beginning with `evidence/` are relative to the shared evidence home
linked above.

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/coordinates|shortcut, depth, fixed-seed and height conventions]].

**Theorem.** Let D_j=j+8. At each stage choose an
arbitrary permutation of D_j,D_j+1,D_j+2,D_j+3. Concatenate the four
parity blocks 1^d0 in that order, then r_j=D_j+1 copies of 110, then
e_j even bits, where

    o_j=6D_j+8, b_j=7D_j+13,
    e_j=floor((o_j+1) beta)-b_j-2, beta=log2 3.       (6.1)

Every resulting formal tape is nonperiodic, DIV*, and H2; its two-adic seed
is irrational. The order choices may vary arbitrarily at every stage.
This is a word-class theorem, not L528 coverage.

## Complete prefix bound

All e_j are positive. The stage multiplier is

    lambda_j=3^o_j/2^(b_j+e_j)
            =2^(2-beta+theta_j),
    theta_j={(6j+57)beta},
    4/3<=lambda_j<8/3.

Put m=3^D/2^(D+1)>12. The four deep multipliers are at least m. Their
combined normalized z-deposit is at most 1/(2(m-1)); the following
depth-two plateau contributes at most 4/m^4. After the terminal even run
the stage is z -> lambda_j z+c_j, with

    0<c_j<1+(8/3)(1/22+4/12^4)<2.

At the start of stage j, write the full prefix as (t_j,O_j,E_j) and
P_j=3^O_j/2^t_j. Then

    Y_j/P_j=1+sum_(i<j)c_i/P_(i+1)<7,
    P_(i+1)>=(4/3)^(i+1).                          (6.2)

Every deposit and every previous stage remains in this estimate.

## The 51-point rotation bound

The elementary exact comparisons 3^665>2^1054 and 3^306<2^485 give

    1054/665 < beta < 485/306,
    339/665 < alpha=6beta-9 < 26/51,
    0<delta=26/51-alpha<1/33915.

For any phase u, the 51 numbers {u+i(26/51)}, 0<=i<51, are one
equally spaced grid. Their sum is less than 26. Subtracting i*delta
moves them by less than 50/33915<1/51. At most one grid point wraps
through zero. Hence

    sum_(i=0)^50 {u+i alpha}<27.

Write j=51m+r, 0<=r<=50. Applied to consecutive blocks of theta_i,

    sum_(i<j)theta_i < (9/17)j+400/17,
    log2 P_j < (43/17-beta)j+400/17.                (6.3)

This is a uniform finite-block argument, not an empirical equidistribution
assumption. In particular beta>26/17 gives the required strict margin.

## Same-seed nonzero certificates

Let d_j be the first chosen deep depth, so d_j>=j+8. Continue that initial
odd run forever: its local shifted fixed-point form is z. At the original
seed the complete form and full primitive division are

    A_raw=3^O_j, B_raw=E_j,
    g=gcd(A_raw,B_raw), (A,B)=(A_raw,B_raw)/g,
    M=t_j+d_j.

The actual formal tape has exactly d_j odd bits followed by a zero, so
v2(A nu_z+B)=M, in particular the value is nonzero. Since g is odd,
division costs no dyadic precision. Also

    h<=3^O_j+E_j=2^t_j Y_j.

Equations (6.2)-(6.3) give the aligned lower bound

    M-log2 h > (beta-26/17)j+8-log2 7-400/17 -> infinity.  (6.4)

If nu_z=p/q were a fixed rational with q odd, then the nonzero ordinary
integer Ap+Bq would obey 2^M<=(|p|+|q|)h, contradicting (6.4).
Thus the seed is irrational. Positivity of an ordinary seed is more than
is needed for this particular grammar.

## H2, divergence, and controls

The first shallow anchor in each stage has depth two. Later depths in the
same plateau are at most two, and the trailing zero run has depth zero.
A deep depth in stage i>j is at most i+11 and occurs at offset at least
3(i+8) from the selected anchor of stage j. Its pd score is therefore
at most 3(i+11)-6(i+8)<6. Thus these anchors are cofinal pd times of
fixed depth two. Unbounded deep depths imply nonperiodicity. Within a
stage the multiplier never falls below its value at the stage start,
and P_j>=(4/3)^j, so DIV* holds.

For 3x-1 the deposits change sign; the analogous formal tapes are the
negated seeds and satisfy the same height/nonzero argument. Its cycle
through 5 does not satisfy this grammar or its unbounded-depth condition.
For 5x+1 the lattice is z=3x+1, and the same parity word accumulates the
extra multiplier (5/3)^(sum o_i). The quadratic prefix cost invalidates
(6.3). No conclusion about arbitrary 5x+1 divergence is drawn.

`evidence/util/perturbed_excursions.py` checks full prefixes and gcds through 128
base-three stages, and exact mismatch valuations at the first eight cuts.
The last surplus lies in (22,23]. The same-word base-five check has score
in (-3324,-3323] already at stage 31. The universal theorem is the proof
above, not extrapolation of those finite scores.
The local constant estimate uses only that there are four depths at least D.
It therefore also applies when the fourth depth is D+c with c>=3, provided
the subsequent plateau has D+1 blocks and the same stated bound on its
complete stage multiplier. This is the lemma used in the phase variants.
