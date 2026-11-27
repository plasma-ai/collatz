---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/audits
title: "Innovation and collision-supply audits"
desc: "The new endpoint already enters the resolvent weight; collision supply is necessary but not sufficient, and finite tests retain their exact scope."
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T04:45:00Z
---

# Innovation and collision-supply audits

***

These author calculations distinguish exact identities from the missing
permanent supplier. They use the notation of the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/construction|original-source curvature sketch]].

## A new-endpoint self-response is not a past relation

Let W_lambda(Y)=integral lambda Y/(1+lambda Y). Exact subtraction gives

    W_lambda(Y_(N+1))-W_lambda(Y_N)
      =integral lambda(1+2Re(conjugate(F_N)m_N))
       /[(1+lambda Y_N)(1+lambda Y_(N+1))].           (1)

Source reinsertion Q_N+u^n=F_(N+1) makes this the full packet/joining
increment plus reinsertion. It retains the actual new density.

At N1, divide out F_1 and put z=m_1/F_1. The nonzero time exponent
makes z Haar on the circle; there is no old nonzero-lag displacement.
Nevertheless, with omega=lambda/[(1+lambda)(1+lambda|1+z|^2)],

    2integral omega Re(z)
      =[1-(1+2lambda)/sqrt(1+4lambda)]/(1+lambda)<0.

Integrating1/(a+b cos(theta)) and then expressing its cosine numerator
as a denominator minus a gives this formula. The full innovation is
1/(1+lambda)-1/sqrt(1+4lambda). Thus a negative cross term in(1)
need not be supplied by a relation among past terms: its weight already
contains the new endpoint. The old-weight expansion of L4848 separates
this dependence explicitly; its signed payment is still open.

On the fixed source1 cycle, |F_N|,|Q_N|<=5 on |1-s^2|>=1, of measure
2/3. Hence the unsigned reinsertion numerator has integral at least
(2/3)lambda/(1+25lambda)^2 for each N. An unrestricted O(1/N)
estimate for this term is false. Its decay under a divergence hypothesis
is unproved here. An endpoint telescope identifies an estimate's
consequence; it does not prohibit estimating its signed parts.

## Necessary collision supply and the missing converse

Let Ppair_N count pairs of distinct equal time-lag/spatial-displacement
pairs, with multiplicity binom(c,2). The
[[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_index|collision-price identity]]
is E_N=integral Y_N^2=2N^2-N+4Ppair_N. Cauchy-Schwarz gives
W_r(Y_N)>=N^2/(N4^r+E_N). With
S(N)=sum_(r>=r0)W_r(Y_N), one obtains

    S(N)>=[N^2/(2E_N)](log_4(E_N/N)-r0).

A negative right side is harmless. Since E_N>=N^2, S(N)<=C implies

    Ppair_N>=N^2(log_4 N-r0)/(8C)-N^2/2+N/4.          (2)

The normalization is M_N/log4<=S(N)<=M_N/log4+1 at r0=0,
by integral comparison of the decreasing scale summand. Restoring a
fixed r0 costs only a fixed amount. The literal difference M_N-S(N)
need not be bounded.

The collision pinning bound of L4843 is span dependent:
x_t<=4(2a)^(g+h). On a divergent orbit, each fixed span eventually
disappears; spans growing with N are not controlled. Repeated parity
words do not force equal displacements because the displacement for a
fixed word is (3^o/2^h-1)x+B/2^h, with nonzero slope. Distinct words
must solve the original exact integer pinning equation. Pigeonholing
displacements in a generic interval of at least N distinct states does
not supply(2). A lower abundance theorem using future full-pd constraints
and exact forcing remains unknown.

Even much more collision supply is not a converse to bounded mass. For
even m, take n=2^m, N=2m, and write F_(2m)=H_m+s^m R_m, where H_m
is the descending power-of-two prefix and R_m the length-m prefix of the1,2 cycle.
The final cut is full pd of depth1. Repeated zero displacements
in R_m give

    Ppair_(2m)>=sum_(j=1)^(m/2-1)binom(m-2j,2)=m^3/12+O(m^2).

H_m has no pair collisions: for each lag h its differences are distinct
multiples of powers of two. Its energy2m^2-m and L4823 give
M(H_m)>(1/2)log(2m). The period denominator gives M(R_m)<=log6.
Since1+|F-R|^2<=2(1+|F|^2)(1+|R|^2),

    M(F_(2m))>=(1/2)log(2m)-log12,                    (3)

which diverges along this family of seeds despite its cubic collision
count. The seed varies: (3) does not refute a permanent C(n,V).

## Scope of the finite first tests

The evidence replays the following exact original-source controls. Full
pd means that the complete orbit and one final period were checked;
the inequality's right side only increases on subsequent periods.

| Source and cut | Ppair_N | 10o>17e | Full pd |
| --- | ---: | --- | --- |
| 27,61 | 18 | yes | yes |
| 63728127,590 | 0 | no | yes |
| 2081751768559,700 | 0 | yes | no |
| 2^100-1,600 | 0 | no | no |
| 2^300-1,700 | 0 | yes | yes |
| 5x+1 source7,700 | 0 | no | not certified |
| 5x+1 source2^60+1,700 | 0 | no | not certified |

The original packet census scans odd seeds below5000 with a nonempty
A_0 packet, the binary cutoff, strict count and depth at most3. It
finds8603 full-pd qualifying cuts and no E_U<E_Z. Its smallest
difference is6 at source15,N6, with E_U=56,E_Z=50. It attempts
periodic-tail cuts, but none meets the strict-count filter: the tail
qualified count is zero. This leaves the weak-scale strict packet sign
unrefuted, without establishing it at other sources or useful scales.

The powers-of-two tests m=8,16,32,64 give pair counts54,476,3960,32240
at N=2m. Completed sources(4^j-1)/3 for j=2,4,8 and signed cycles
5,17 are also retained. The smooth tape4(t+5)^2+1 has no pair collision
at length128 but fails forcing at its first step. These finite facts
neither supply(2) on a hypothetical divergent H2 source nor exclude a
joint weighted proof of the curvature bound. They reject the indicated
inferences, while the rational curvature construction remains available.
