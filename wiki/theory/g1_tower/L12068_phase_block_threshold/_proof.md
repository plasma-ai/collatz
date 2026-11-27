---
name: theory/g1_tower/L12068_phase_block_threshold/_proof
desc: "Author proof: Every divisor block encoding with at least three phases fails the specified published q-series threshold at log2 3."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12068_phase_block_threshold/_proof

***

The decreasing-series integral bound and pi^2>9 give

    Z(a,b)<(1/b^2+1/(ab))/9.

Consequently the sum of the two Z terms is less than

    z_m=(1/(m+1)^2+1/((m+1)(m+2))+2/(m+2)^2)/9.

It suffices to prove alpha+(3/2)(beta+z_m)<d/3. This also gives
beta+z_m<2d/9<2d/3, so the denominator is positive. The threshold
comparison then follows by multiplying by that positive denominator.

For m>=3, use alpha<=(2m+1)/(6m^2), beta<1/(3m), and z_m.
Each displayed upper term decreases with m. At m=3 their combined
value is less than 1/3<=d/3. For m=2 we have d>=2, so
alpha<=3/16, beta<1/6 and the combined value is less than 2/3.
For m=1 we have d>=3, so alpha<=7/18, beta<1/3 and the combined
value is less than 1. These endpoint comparisons are rational and
are checked exactly by the accompanying evidence. Finally 3^2>2^3
gives log2 3>3/2.

The threshold formula is the stated specialization of
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev (2011), Theorem 1.1]]. The arithmetic comparison does not
use that theorem's conclusion or assert a re-proof of it. The phase
identities and point-separation calculation are in the research page.
