---
name: research/spine_potential/late_source_green/band_renewal/finite_tests
desc: "Finite source, Fourier and transport domains support exact local certificates and explicitly exploratory diagnostics, with no all-band extrapolation."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# research/spine_potential/late_source_green/band_renewal/finite_tests

***

The exact finite results are [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]] and [[theory/spine_potential/L11960_finite_band_renewal_certificates/_index|L11960]]. Their portable
entry point reconstructs the data and checks the rational inequalities.
This page records the remaining finite first tests at their actual scope.

The two laws mu_K and nu_K can be advanced together by merging their
sorted even and odd image streams. This avoids scanning empty endpoint
ranges at every age. Integer states have overflow guards; the exploratory
weights are floating. For q=1/4 and A=(9/10)kappa^(-K), the observations
are:

| K | first b with pointwise ratio R_b<=A | first b with every mu image in {1,2} | first b with raw reset cost <=0.9 | first b with A=1 signed-remainder cost <=0.9 |
|---|---|---|---|---|
| 9 | 103 | 103 | 84 | 89 |
| 12 | 152 | 152 | 100 | 130 |
| 14 | 179 | 179 | 127 | 135 |

The coincidence in the first two columns is not asserted for other
bands. These tests do not produce a merger theorem independent of
arrival at a cycle. The separate integer certificates prove the K=9
all-future comparison and all three raw reset boundaries, including
their early windows; the floating table is not their warrant.

The original 63728127 has at age 275 the exact state 8885169058
and 178 odd steps, so its raw reset cost exceeds 879 ([[theory/spine_potential/L11966_linear_raw_reset_clock/_index|L11966]]).
No age from 25 through 377 can even pay that atom at allowance 0.9.
The first atom-level allowance is at age 378; other originals of
the same band remain to be paid. The controls 13,20,27,31,81809,
319804831 and the moving all-odd originals for 9<=K<=256 are
retained in the same exact replay.

An exploratory complete census followed originals in B0 through B28
until they reached 1, with the 1-2 cycle contributions then generated
analytically. It used q=0.25,0.49,0.75,1 and 1500 time slots; no
overflow or uncaught orbit truncation occurred in that computation.
The largest displayed u values were approximately 1.106682,1.219789,
3.671665,15.585830 respectively. For q=1/4, the largest future FF
coefficient was about 0.873669 in B9 and 0.636756 in B17, with no
missing destination mass in bands 9 through 17. These are floating
observations, not certificates of infinite estimates.

The optional evidence producer retains the census algorithm, refuses
overflow or unfinished plus orbits, and chooses only comparator bands
fully contained in its finite domain. It defaults to B0 through B16;
`--bands 28` reproduces the larger exploratory domain. This census is
not a premise of any proof and is not run by the certificate entry
point. No larger census is needed to continue the signed construction.
