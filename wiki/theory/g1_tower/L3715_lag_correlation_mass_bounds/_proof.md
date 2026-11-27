---
name: theory/g1_tower/L3715_lag_correlation_mass_bounds/_proof
desc: Exact fourth moments, complete-run multiplicity bounds and a positive integer counterexample to a count-only converse.
tags: []
sources: []
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3715_lag_correlation_mass_bounds/_proof

Write F=sum_(t<N)s^t u^z_t on the two circles, with normalized Haar
measure. Let c_p(d) count its actual integer differences at lag p, and
X=sum_(p>0,d)c_p(d)(c_p(d)-1). No exponents are reduced modulo an integer.

## Moment and logarithmic estimates

The zero time row of |F|^2 is N. Its positive time row p is
C_p(u)=sum_d c_p(d)u^d. Parseval therefore gives

    A=integral |F|^4
     =N^2+2sum_(p>0,d)c_p(d)^2
     =2N^2-N+2X.                                         (1)

Set Y=|F|^2. For 0<=y<N, Cauchy--Schwarz applied above the level y
gives Pr(Y>y)>=(N-y)^2/A. Layer cake then implies

    M=integral log(1+Y) >= N^2 I(N)/A,
    I(N)=integral_0^N (1-y/N)^2/(1+y) dy
        =((N+1)/N)^2 log(N+1)-3/2-1/N.                   (2)

For the stated h normalization, time Jensen and ordinary Jensen give
log E(h)>=M. This proves the general bound. In particular E(h)<=C
implies C>=2 and

    X >= (N^2/2)(I(N)/log C-2)+N/2.                      (3)

Thus a bounded supplier needs an excess of order N^2 log N in these
counts. Equation (3) is a necessary condition, not a converse. The exact
positivity threshold for its right side is I(N)>(2-1/N)log C.

## One complete odd run and following return

Consider distinct positive states of T_(a,c), a>=3 odd, c=+1 or -1.
A nonconstant odd branch strictly rises and a halving branch strictly
falls. Suppose the prefix starts at the odd run, contains its entire
following halving return, and ends at the next odd state.

Fix a lag p. Starts with both endpoints in the rising segment have a
positive difference, strictly increasing with the start. Starts with both
endpoints in the falling segment have a negative difference, also strictly
increasing with the start. In the crossing segment the first endpoint
strictly rises and the second strictly falls, so their difference strictly
decreases. Each class contributes at most one occurrence of a given d;
the first two cannot share a d because their signs differ. Hence

    c_p(d)<=2,       X<=N(N-1)/2,       A<=3N^2-2N.       (4)

Since I(N)>=log(N+1)-3/2, (2) gives

    E(h)>=exp(-1/2)(N+1)^(1/3).                          (5)

This proof includes the full return and the final odd endpoint. It cannot
be applied to a selected subblock of a longer graph while discarding the
remaining rows. Varying the source with the run depth does not bound C(n).

More generally let R be the number of parity runs in a distinct prefix.
The partitions of t according to the runs containing t and t+p have a
common refinement with at most 2R-1 intervals. On a same-parity interval,
the nonzero difference scales by 1/2 or a/2 at each step, so is injective.
On an opposite-parity interval it strictly rises or strictly falls.
Consequently

    c_p(d)<=2R-1,
    X<=(R-1)N(N-1),
    A<=2R N^2-(2R-1)N.                                  (6)

These estimates hold for the signed and quinary controls as well. They
give no ternary-specific upper gain and no sufficient bound for an H1 source.

## A counterexample to the count-only converse

Take the single positive integer sequence

    z_t=t+1+floor(log_2(t+1)).                            (7)

At N=2^k-1 its final affine segment has length L=2^(k-1). All L-p
internal pairs at lag p<L have difference p. Therefore

    X_N>=sum_(p=1)^(L-1)(L-p)(L-p-1)=L(L-1)(L-2)/3.     (8)

Nevertheless its cofinal logarithmic mass is unbounded. To see this, write
the infinite formal graph as F(s,u)=u G(su,u), where

    G(z,u)=sum_(t>=0)z^t u^floor(log_2(t+1)).

If G were rational over Q(u), clear denominators and remove any common
u+1 factor from numerator and denominator. Specializing u=-1 then gives
a nonzero polynomial recurrence for the bounded sequence
(-1)^floor(log_2(t+1)). Any sequence in a finite alphabet satisfying an
eventual fixed recurrence is eventually periodic: its finite set of
recurrence states has a deterministic successor. This sequence instead
has unbounded constant stretches and infinitely many sign changes.
It is not eventually periodic, so G is not rational.

The integer-Hardy argument in
[[theory/g1_tower/L3710_depth_multiplier_criterion/_proof|L3710's proof]]
applies to polynomial coefficient series such as G: bounded cofinal
logarithmic mass supplies a normalized Hardy quotient and then rationality
over Q(u). The shear (s,u)->(su,u) preserves Haar measure, so the same
mass conclusion applies to F. A bounded subsequence would contradict
nonrationality; hence its mass tends to infinity. This establishes the
counterexample to the source-free converse, not to a statement restricted
to actual shortcut H1 sources. Sequence (7) is not such an orbit.

## Periodic controls and scope

For a cycle of period P put
r_l(d)=#{i mod P:y_(i+l)-y_i=d}. Grouping start phases at each lag gives

    X_N ~ N^3/(3P^3) sum_(l=0)^(P-1)sum_d r_l(d)^2.

The coefficient reduces to (2P-1)/(3P^2) when every nonzero phase lag
has injective differences. Without that extra condition the general
formula is the applicable one. Cubic counts are consistent with the
bounded periodic multipliers of the controls.

The consumer implication that a hypothetical divergent H1 source has
unbounded mass is not a prohibition on proving a conflicting source-specific
upper bound. Such a bound would prove the target by contradiction. Neither
the finite tests nor (3)--(6) bound an unknown source-dependent constant.
