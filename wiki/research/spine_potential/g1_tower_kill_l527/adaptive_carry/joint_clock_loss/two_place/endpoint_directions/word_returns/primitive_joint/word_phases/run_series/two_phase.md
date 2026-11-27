---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase
desc: "A direct specialization of Rochev 2011 Theorem 1.1 excludes every eventually two-phase arithmetic run schedule; the full published theorem remains an external premise."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase

***

This is reference coverage using the published theorem of Rochev,
*On linear independence of values of certain q-series*, Izvestiya:
Mathematics 75 (2011), Theorem 1.1. The theorem's definitions and complete
statement on printed pages 177–180 were checked against the English
publication. The specialization below is re-derived; the theorem's full proof
is an external published premise, not an independently re-proved result.
See [[../library/rochev_2011_q_series_linear_independence/theorem_1_1|the theorem statement]].
No similarly titled preprint is substituted for it. The corpus also
records its two-point window in the repeated-depth setting in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|the phase comparison]].

Suppose, after a finite prefix, the odd-run lengths are

    r_(2t)=a+Dt, r_(2t+1)=b+Dt,  a,b,D positive integers.

Set u=2/3. Direct summation gives

    sigma_(2t)=(t+1)a+tb+Dt^2,
    sigma_(2t+1)=(t+1)(a+b)+Dt(t+1).

For Q=u^(-2D), define T_Q(z)=sum_(t>=0)z^t Q^[-t(t-1)/2] and put
z_0=4u^(a+b+D), z_1=4u^(a+b+2D). The run series splits exactly as

    Psi=u^a T_Q(z_0)+2u^(a+b)T_Q(z_1).

Rochev's f_Q(alpha) equals T_Q(alpha/Q). Use the field of rational numbers, the binary place,
polynomial P(y)=y and denominator polynomial 1, at the two arguments
alpha_s=Qz_s, with derivative multiplicities s_1=s_2=1. The arguments
are nonzero and their ratio is u^D=Q^(-1/2), which is not in Q^Z:
comparing ternary valuations would force an integer exponent to equal
-1/2. Since P(0)=0, the second point restriction is just nonvanishing.
Also P(n,Q^n) is never zero and |Q|_2>1.

The theorem's parameters are

    lambda=log2 3,
    alpha=5/24, beta=7/54,
    gamma=7/54+Z(4,3)+Z(4,4),
    Z(a,b)=pi^(-2)sum_(n>=0)(an+b)^(-2).

Here gamma>beta. The decreasing-series integral bound and pi^2>9 give
Z(4,3)<7/324, while Z(4,4)=1/96. Thus gamma<2/3 and the theorem's
threshold obeys

    (2/3+alpha)/(2/3-gamma)
       > (2/3+5/24)/(2/3-7/54)=189/116>8/5>log2 3.

The last comparison is 3^5<2^8. All hypotheses therefore hold, and
1,T_Q(z_0),T_Q(z_1) are linearly independent over Q in Q_2. Since
both displayed rational coefficients are nonzero, Psi is irrational.
It cannot equal -(X+1) for a rational X. A finite prefix is an
invertible rational affine transformation of the source, so eventual
two-phase schedules are excluded as well.

This statement does not cover arbitrary irregular run schedules or a
growing number of phases. Pairwise independence cannot replace joint
independence of a growing sum. The same upper bounds give a threshold
less than 324/187<2; multiplier five has lambda=log2 5>2, so this
particular application supplies no five-map exclusion.

The evidence checks the first 60 terms for each of five retained triples
(a,b,D), the point ratio, and the exact rational threshold comparisons.
It tests the application and explicitly records that the published
theorem's proof is not an executable evidence claim.
