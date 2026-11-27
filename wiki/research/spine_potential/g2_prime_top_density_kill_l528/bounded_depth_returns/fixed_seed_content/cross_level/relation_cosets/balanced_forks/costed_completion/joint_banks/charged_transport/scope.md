---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/scope
title: Transport failures, repairs and positive-integer scope
desc: |
  Exact scopes of the two-bank drift obstruction, residual repair, H2 control and block-transfer test.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Transport failures, repairs and positive-integer scope

***

## Two consecutive exits

Use the exit notation of
[[theory/g2_divergence/L4328_charged_square_completion/_index|L4328]].
At the first exit write n=2^u*q, u=T+k, with k the zero suffix length.
Let h=v2(q+1) be the next one-run length, c=3^h and
D=2^u*(3^h-2^h). The next exit satisfies exactly

    a'=c*a, b'=c*b+D, n'=c*n+D,
    gcd(q,q')=gcd(q,3^h-2^h).                        (1)

The last identity uses the oddness of q and removes only powers of two.
For optimal completions at the same fixed kappa=6^v2(z), with divided
constant coordinates B,B', the shear recurrence is

    kappa*z*(m'-c^2*m)
      =-2cbD-D^2+q'^2*B'-c^2*q^2*B.                 (2)

It follows directly by subtracting L4328's charged formula. In particular
bounded B and B' do not imply a small raw correction.

Suppose the one positive orbit diverges. Put K=3^h-2^h,
alpha=K/c>=1/3 and beta_T=b/(2^u*q). L4328 gives beta_T->beta>0.
The main term and error in (2) obey

    Mmain=2cbD+D^2=c^2*2^(2u)*(2alpha*beta_T*q+alpha^2),
    |Rerr|=|q'^2*B'-c^2*q^2*B|<=5*kappa*z*c^2*q^2.

Here |B|,|B'|<=kappa*z and q'<=c*(q+1). Every positive orbit step
has z_(t+1)<=3z_t/2, so

    q/2^(2u)<z*(3/8)^T*2^(-3k) -> 0.

Therefore Rerr/Mmain->0, and

    |m'-c^2*m|/(c^2*q^2) -> infinity.                (3)

This conditionally rules out an O(c^2*q^2) transported correction for
these independently height-optimal shears. It is not a counterexample
to the target, and says nothing about all common multibank cancellations.
The same proof works with multiplier five, replacing alpha's bound
by 3/5 and 3/8 by 5/8; it supplies no ternary-only exclusion.

The first raw common difference is also explicit:

    S'-c^2*S=D*(2ca,2cb+D).

Its full content is 2D. After division the leading coefficient is ca,
a power of three, and the constant coefficient cb+D/2 is a three-adic
unit. Its primitive value is 2^(u-1)*(2cq+K), with positive odd final
factor. Thus Q<=z/(2cq+K)->0 under divergence. This closes the first
difference attempt, not its subsequent charged completions.

Exact cancellation of the two constant squares has primitive weights
((b'/g)^2,-(b/g)^2), where g=gcd(b,b')=2^d*gcd(b/2^d,K).
For b>0 their coefficient cost exceeds (b/2^d)^2: b'/g is greater
than (3^h/K)*(b/2^d), which is greater than b/2^d. The output is a
multiple of Z. For more banks, L4329 gives the full cancellation
cost and the repaired nonzero-residual family instead of extrapolating
this particular two-bank failure.

## Full cancellation, then residual repair

For source 704, exits (20,24,27), exact common cancellation uses

    (-334530355104,1193170045,-81586741).

Its raw square coefficient cost is 335805111890, and its displayed
original-prefix cost is 253725025033492049085696. The primitive row
is Z, with Q=64. Completing AFTER this raw mixture gives
Q=70368744177664/99955602589, with displayed prefix cost
253725056601492116960910. Thus raw collapse to Z does not dispose
of the adaptive charged route. These prices are for explicit
representations, not all-scalar minima.

At the least positive residual, L4329 proves that the primitive
precision is exactly u-1 for all parameters. Raising the residual to
2^G restores arbitrary extra precision while keeping nonvanishing and
full content explicit. This repairs the failed precision step; it does
not repair the open moving-height step in the [whole sketch](_index.md).

## What pd does and does not supply

An actual pd anchor of depth e reaches its exit after e steps, then
has a zero suffix of length k and a next one-run of length h. Applying
the pd condition at the start of that next run yields

    3h<=5e+2k.                                      (4)

It uses the ACTUAL k. It neither replaces h by e nor bounds k or gaps
between selected returns. Arbitrarily many additional runs can enter
the coefficients C_i,D_i of a selected triple. Equation (4) supplies
no estimate of g0 or of B_theta at high dyadic precision.

An H2-only content-growth premise is false at one ordinary positive
source. The z=2 orbit is 2,3,2,3,...; every 2 is globally pd at depth
one. At exit triples T=2r+1,T+2,T+4, r>=1,

    C=(1,3,9), D=(0,1,7), a=3^(r+1), M=2^T, s=M-a,
    J_1/2=3s+M/2, J_2/2=63s+49M/2.

The second expression minus 21 times the first is 14M. The first is
odd and equals -3^(r+2) modulo 7, so gcd(J_1/2,J_2/2)=1. Thus
g0=1 at all these genuine pd banks. DIV is essential to any proposed
content-growth selector. This is not a counterexample to DIV+H2.

## Dyadic cancellation control

The finite two-prefix census uses coefficient l1 budget 1024 at the
first four consecutive exit pairs of sources 704,77032,837800,63728128
and quinary z=22, whenever the time gap permits positive excess.
For T<U, positive excess of valuation over the termwise floor requires
the earlier coefficient to be 2^(U-T) times an odd integer and the
later coefficient to be odd. Sign reversal lets the former be positive.
The replay exhausts that primitive subset: 396518 nonzero pairs on
18 exit pairs. It finds excess in both maps, including 20 bits at
source704 times(6,8), input cost835, and 15 bits at quinary22
times(13,15), input cost73. Their completed prefix prices are 795904
and 5139967383 respectively. This first test does not support an
automatic ternary separation. It also cannot rule out a stronger
hypothesis-dependent separation or an arbitrary-H2 selector.

## Restricted block-class first test

The address class {110,1110}^omega is already the
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/steady_drift_lift_forcing/_index|steady-drift subproblem]],
not a reduction of the whole target. Its positive block maps are
(9z+4)/8 and (27z+8)/16. Its two-adic inverse branches are
(8z-4)/9 and (16z-8)/27; their images have distinct depths two and
three. The three-adic forward branches contract by 3^-2 and 3^-3.
After a block the residue is 5 modulo 9; after another, the two last
blocks give 23 and 14 modulo 27, respectively.

The corresponding separated-similarity equations are

    2^(-3s_2)+2^(-4s_2)=1,
    3^(-2s_3)+3^(-3s_3)=1.

Their roots are approximately 0.2877607870840 and 0.2559588830595.
Each is strictly below 1/3, by direct substitution in its decreasing
equation, so their sum is below one. This elementary calculation is
not an integer-exclusion theorem.

The attempted transfer has two missing steps. These sets are supplied
in different nonarchimedean spaces under affine block maps, not as
real multiplication-by-two and multiplication-by-three invariant sets.
Even binary digit deletion fails: the first inverse branch fixes -4,
but deletion gives -2, of depth one, outside either allowed start.
No conjugacy preserving the needed integer condition has been provided.
Furthermore a dimension-zero intersection estimate would not exclude
a specified integer. The signed maps have the same contraction ratios
and the ordinary cycle 4,6,9,4 with constant address 110. It refutes
only a dimension-only emptiness inference, not an estimate using DIV.

[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|The held
intersection theorem concerns real invariant sets]]; its hypotheses
have not been transferred here. [[../library/stewart_1980_two_bases/theorem_1|The
held two-base digit theorem concerns counts of canonical digits]],
not arbitrary affine block restrictions. Neither estimate is imported
as a premise, and no Bugeaud--Laurent or ESS estimate is used.

The exact finite block enumeration gives minimum positive representatives
4,40,604,1096360,108977320,1305765478396 at block counts 1,2,4,8,12,16.
The signed minimum is always 4. These are different finite cylinders
and different sources. Divergence of their minima at ALL block lengths,
and the desired fixed positive-integer exclusion, remain unproved.

All this evidence is author-derived. Its [entry point](evidence/_index.md)
reconstructs the histories and raw coefficients; no cached output or
private artifact is a premise.
