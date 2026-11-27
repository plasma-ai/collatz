---
name: theory/spine_potential/paid_excursion/L12978_persistent_positive_fitted_source/_proof
title: "L12978: A positive fitted source survives every live widening"
desc: "Author argument for the stated scope of L12978."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12978: A positive fitted source survives every live widening

***

The word 11111000 has positive rational cycle source 211/13 and multiplier
243/256. Four initial odd steps map m_*=2531/1053 to 211/13. At four-step
block times, normalized states therefore satisfy

    Gamma_(j+3)=(256/243)Gamma_(j+1).

Writing h_j=Gamma_(j+1)-Gamma_j and rearranging gives the stated three-row
identity, including j=0. The recurrence includes the initial transient.
It puts the rational source in the span of the three carry rows.

The integer 979 solves 2531+979*2^252=0 modulo 1053. Thus m_I is an
ordinary positive integer with v_2(m_I-m_*)=252. Native odd-denominator
parity arithmetic agrees with the center for all 252 steps. Every prefix
coefficient is at least one: the smallest coefficients after the initial
four odd steps occur at complete eight-step returns, and
(81/16)(243/256)^31>1. The terminal coefficient is less than two.
The next native parity flips from the center's odd branch to even, so the
first drop is at 253. This is also checked step by step, with pairwise
distinct states and the complete original residue identity.

For h=3, wholly live widths have 4(3+K)<253, hence K<=60. The first
three columns of the carry matrix have rank three; K<3 has no source
kernel. At K=3, exact weighted projection gives a_3=169/1206928>0.
The constant reserve cannot decrease when columns are added at fixed
height, since it is a least-squares residual with extra nonnegative terms.
Consequently a_K>0 for all 3<=K<=60.

On this fixed word the normalized sources translate by m_I-m_* and the
carries do not change. If P is the complete weighted complement projector,

    P Gamma(m_I)=(m_I-m_*)P1.

This proves the profile, root and floor at every allowed width. At K=6,

    a_6=3034601850733372601461/4931342105708576080352016.

The complete energy is tiny because the ordinary separation is large.
The result refutes a universal finite sign-widening construction, not
energy payment, arbitrary coherent widening, eventual survivor bounds,
or L529. A rational center was used to construct and analyze the integer;
it never replaced the source paying the bank.
