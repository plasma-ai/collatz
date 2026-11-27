---
name: theory/g0_cycles/L1101_paired_target_strict_descent/_refutation
title: "Canonical paired targets do not give a nonzero strict descent: refutation"
desc: "Complete author argument with its hypotheses, controls, and remaining scope limits."
tags: []
sources: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Canonical paired targets do not give a nonzero strict descent: refutation

***

For a valuation word w=(a_0,...,a_(K-1)), each a_i>=1, put
q_0=0, q_i=sum_(j<i) a_j, A=sum_i a_i, and

    rho_w=sum_(i=0)^(K-1) 3^(K-1-i)2^q_i,
    Delta_w=2^A-3^K.

Composition of x -> (3x+1)/2^a gives the periodic point
rho_w/Delta_w. Its odd-denominator rational trajectory has this actual
valuation word. It is an original positive integer cycle exactly when
Delta_w>0 and Delta_w divides rho_w. For the empty word, both rho and
Delta are zero. All proofs here have author standing only.

[[theory/g0_cycles/L1100_fixed_conductor_residual_transport/_index|The transport law of L1100 defines the targets]] at each prefix cut, with the original conductor D fixed.

Under integral affine closure, the least nonnegative target representative
is just R_c^theta(V) mod D, so its quotient is

    Q_c = floor(R_c^theta(V)/D).

For the centered target in [-(D-1)/2,(D-1)/2], Q_c is the nearest integer
to R_c^theta(V)/D. There is no half-integer tie because D is odd.

Neither normalization preserves the needed nonzero property. At a
one-letter suffix V=(1),

    R_c^theta(V)=theta(c-2).

For any fixed finite list of pivots c>=4, every centered quotient is
zero as soon as D>2 theta max(c-2). With pivots 4 and 8 it suffices that
D>12 theta. A hypothetical original nontrivial cycle has some valuation
1 (otherwise all odd steps strictly decrease); it can be rotated to
end in that letter. Thus for theta=1 and D>12 the canonical paired
quotient is forced to be zero before the empty word, even under the
original integer-cycle hypothesis. This is a consequence of the
normalization, not a contradiction or a proof that such a cycle exists.
Asserting an additional nonvanishing theorem would still need its own
argument.

The following actual primitive rational-lattice cycle tests more than
that one-letter endpoint. Use

    W = 3^1 1^5 2^13 1^5,
    K=24, A=39, D=267326277407,
    rho=8448589928611,
    gcd(D,rho)=14791, theta=18073577,
    n=theta*rho/D=571198021.

The literal odd orbit of 3x+theta closes at this integer n, and its
minimum is 59525975>3 theta. Its valuation word is primitive: the
cyclic word contains exactly one letter 3. The normalized orbit is
a positive rational 3x+1 orbit with reduced denominator theta>1.
It is NOT an original integer-cycle witness.

For centered targets its exact paired quotients and targets are:

| A_P | (Q_4,Q_8) | (t_4,t_8) |
| --- | --- | --- |
| 0 | (553124444,2837916528) | (0,0) |
| 3 | (72323004,354739566) | (-114767213950,0) |
| 8 | (1914674,10049351) | (-45653855502,91000460195) |
| 34 | (0,0) | (7627049494,22881148482) |
| 39 | (0,0) | (0,0) |

At A_P=34 the nonempty suffix is 1^5. Its unit-offset residuals
are 422 and 1266; multiplying by theta gives exactly the two nonzero
targets in the table. Both quotients vanish, with full actual affine
closure, positivity, primitivity, and normalized minimum greater than
3 retained. Least nonnegative lifts give the same premature zero there.

There is also a strict failure of monotonicity for least nonnegative
lifts. Rotate this same cycle to start at the first 1^5 block. At the
cuts A_P=31 and 36 the states are respectively

    (Q_4,Q_8)=(0,0),   t=(20567730626,68643445446),
    (Q_4,Q_8)=(-1,0),  t=(267253983099,0).

The suffix at the second cut is (3), and the max absolute quotient
increases from 0 to 1. This increase is stated for least nonnegative
lifts only, not for centered lifts.

Even a proposed strict decrease restricted to nonzero states fails
on another primitive four-block control:

    W = 3^2 1^13 2^14 1,
    K=30, A=48, D=75583844616007,
    gcd(D,rho_W)=499, theta=151470630493.

Rotate to start after 3^2. Its integer start and minimum are both
663965227427>3 theta, and its numerator at that rotation is
331318648486073. The cyclic valuation word has one maximal 3-block,
so it is primitive. With least nonnegative lifts, the cuts A_P=41
and 42 have

    (Q_4,Q_8)=(-1,0), t=(64980900481497,8179414046622),
    (Q_4,Q_8)=(-1,0), t=(68919136874315,0),

respectively. The remaining suffixes are (1,3,3) and (3,3).
The positive max norm is 1 at both cuts. Targets still carry substantial
arithmetic when the quotient fails to decrease.

These are four constant-valuation blocks, not four odd/even blocks or
four level arcs. Their odd/even block counts are m=p+r, respectively
14 and 16; their level arc counts are not asserted here.

**Standing:** nonvanishing for both canonical lifts is false on the
stated rational-lattice class, and conditionally fails at the stated
unit-offset endpoint. Monotonicity and strict decrease for the least
nonnegative max norm have the exact controls above. These controls do
not refute an additional original-integrality-only theorem; theta=1
is precisely the hypothesis they do not have.
