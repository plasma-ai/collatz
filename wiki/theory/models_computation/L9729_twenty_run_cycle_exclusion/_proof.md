---
name: theory/models_computation/L9729_twenty_run_cycle_exclusion/_proof
title: "Exclusion of ordinary A/B cycles with at most twenty A-runs: proof"
desc: "A triadic integer floor transported to the global minimum excludes up to twenty contracting runs at any spread."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# Exclusion of ordinary A/B cycles with at most twenty A-runs: proof

***

In normalized coordinates put

    alpha=3^17/2^27, c_A=2^16/2^27,
    beta=3^12/2^19, c_B=2^8/2^19,
    D_A=2^27-3^17=5077565,
    A(z)=alpha*z+c_A, B(z)=beta*z+c_B.

Consider one ordinary mixed cyclic A/B source. Let u,v count its A and B
letters, Y be its least A/B cut, and X its greatest. All normalized cuts
are positive integers congruent to 10 modulo 13, hence at least 10.
Let h be the length of any maximal A-run and Z_h its output.

The fixed point of A is c=2^16/D_A<1. The A-run identity is

    2^(27h)(D_A Z_h-2^16)
      =3^(17h)(D_A Z_before-2^16).

The left parenthesis is a positive integer divisible by 3^(17h), so

    D_A Z_h-2^16 >=3^(17h).                         (R1)

Follow the source from this run's output to Y, using a suffix T with
return (3^n_T z+C_T)/2^E_T. Its cut can be chosen before that A-run is
traversed again: a global minimum is at an A-run's end because A decreases
every ordinary cut and B increases it. Hence T contains at most u-h
A-letters. All its numerator constants are nonnegative. Substitution in
(R1) gives

    D_A*2^E_T*Y-(D_A C_T+3^n_T*2^16)
        =3^n_T(D_A Z_h-2^16) >=3^(n_T+17h).

In particular, since beta>1,

    Y > 3^(17h)*alpha^(u-h)/D_A
      = 2^(27h)*alpha^u/D_A.                      (R2)

This does not assume that the longest run ends at the minimum. The
suffix transports its integer lower bound to the actual minimum. That
is the point which extends the two-run test to arbitrary run placements.
It uses an actual integer at the run's output; a rational source does
not have the unit spacing used in (R1).

## Twenty-run exclusion

If there are J<=20 maximal A-runs, some h>=u/20. Exact comparisons give

    alpha*beta^3>1,  alpha^(-161)<512,
    (93312/13)*(243/256)^2>4096.

Positive closure forces alpha^u beta^v<1, so v<3u and its total odd
count n=17u+12v<53u. Every P/Q cut inside an A/B block is at least
(243/256)^2 times that block's normalized input. Every interior odd
label of P or Q is at least its original input. Consequently the least
ordinary odd label m satisfies m>4096Y.

The source product identity and Rhin give

    (2n)^(-133/10) < Delta < n/(3m),
    D_A Y < 2^11*(106u)^15.                        (R3)

For (R3), use D_A<2^23, m>4096Y,
n(2n)^(133/10)/3 < (2n)^15, and 2n<106u. No new effective logarithm
constant or finite analytic premise has been inserted.

If u<=161, following the cycle from X to Y gives Y>alpha^u X:
there are at most u contracting A-letters and all B multipliers exceed
one, with positive translations. Thus X/Y<alpha^(-161)<512, and the
L9727 exclusion applies.

For 162<=u<=180, h>=9. The exact integer comparison

    2^243*alpha^180 > 2^11*(106*180)^15

contradicts (R2)--(R3). For u>=181, raising their required inequality
to the twentieth power would give

    3^(340u) < 2^(513u+220)*(106u)^300.             (R4)

The checker proves the reverse strict inequality at u=181 and

    3^340*181^300 > 2^513*182^300.

The latter makes the reverse inequality persist at every subsequent
integer u, because (u+1)/u decreases. This contradicts (R4) for the
entire infinite range. Primitivity or coprimality of the totals is not
required in this deduction.

**Standing: proved at author level from the displayed inputs.** No
ordinary mixed A/B cycle has at most twenty maximal A-runs. This is a
direct exclusion in the least-maximum argument, not a terminal target
or a conjectured height supplier. It removes a non-flat source class
without using the conditional P/Q flat-core implication.

## Rational hard-profile controls

The subfamily A^h B^k A B illustrates why this is not just the old
peak-profile theorem. At the end of its long B-run, a single A followed
by a single B creates a high B-entry. For all normalized X>=10, the
L9717 production B1 at A(X) is greater than T(x(X)); this is checked by
its positive affine slope and value at 10. All Q's are isolated, so
L9716 also fails and the Q-run gcd selector has no h>=2 choice.

The positive literal +1 rational fixture

    A^256 B^730 A B, type (13141,20828),

has normalized spread greater than 19855, beyond the old spread-512
exclusion, and fails the L9717 boundary height test. Its minimum is
nonintegral and violates the integer floor (R1). The new theorem
therefore does not exclude this rational cycle. The retained fixture
stores its small defining parameters and reconstructs the exact affine
cycle, rather than saving large conductor-dependent decimal data.
The h=7 and h=64 fixtures are also checked.

The retained `evidence/util/press_two_run.py` checks every displayed finite inequality and reconstructs these controls. The run-length and suffix arguments above supply the infinite reduction.

The pure-A case has fixed point 2^16/(2^27-3^17)<1, incompatible with an ordinary cut z>=10. The pure-B case increases every positive cut. Thus the claimed mixed exclusion covers all remaining A/B cycles with at most twenty contracting runs.


The external quantitative premise is [[../library/rhin_1987_pade_effective_measures/proposition|Rhin’s published Proposition, p.160, equation (7)]].
