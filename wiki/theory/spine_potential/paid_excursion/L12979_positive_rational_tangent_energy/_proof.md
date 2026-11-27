---
name: theory/spine_potential/paid_excursion/L12979_positive_rational_tangent_energy/_proof
title: "L12979: Positive rational admission does not bound source energy"
desc: "Author argument for the stated scope of L12979."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12979: Positive rational admission does not bound source energy

***

The perturbation has v_2(epsilon_q)=N. Native parity on odd-denominator
rationals is numerator parity, and two such sources whose difference has
valuation N share N branch choices. Each chosen branch multiplies their
difference by its homogeneous coefficient. All states remain positive
because the center is positive and the perturbation is positive. The
coefficient word is the one in L12978, so it is wholly live.

The carry rows and the constants a_K do not change inside this cylinder.
L12978's three-row identity gives

    P Gamma(m_q)=epsilon_q P1, d_K=a_K epsilon_q^2.

For K>=3, a_K>=a_3>0. Orthogonal projection contracts norm, so

    a_K<=sum_(j=0)^K (j+1)^(-2)<2.

This proves the energy lower bound and its divergence as q increases.
For each finite trajectory, both real endpoints admit an offset: take
t_0=P_N+1 and B=max_(n<=N)lambda_n(t_0-P_n)+1. Then every offset lies
strictly between zero and B. At q=N the retained exact replay also checks
that all 253 states are distinct. No infinite rational survivor is claimed.

If an ordinary integer shares these parities, then 1053m-2531 is a nonzero
integer divisible by 2^N. Its absolute value is at least 2^N. This proves
the distinct ordinary-integer separation; the actual lift of L12978 has
separation 979*2^N/1053. Rational near-tangency and changing finite integer
lifts cannot supply an original-paid integer upper bound automatically.
