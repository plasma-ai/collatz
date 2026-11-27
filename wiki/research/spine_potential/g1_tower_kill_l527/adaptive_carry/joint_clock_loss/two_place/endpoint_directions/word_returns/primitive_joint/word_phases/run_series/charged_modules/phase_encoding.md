---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/phase_encoding
desc: "Every divisor block encoding of the specified q-series threshold fails at three or more phases; staircase tests retain exact finite scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/phase_encoding

***

All new arguments here have author standing. Finite controls do not supply a cofinal estimate or settle L527.

The threshold obstruction is [[theory/g1_tower/L12068_phase_block_threshold/_index|L12068]]. See [[../library/rochev_2011_q_series_linear_independence/theorem_1_1|the published theorem statement]] and [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase|the two-phase specialization]].

The published reference is Rochev, On linear independence of values
of certain q-series, Izvestiya: Mathematics 75 (2011), Theorem 1.1,
pp. 179-180. Only its parameter specialization is used here; the full published theorem remains external. No similarly titled preprint is substituted.

Let p,D and a_0,...,a_(p-1) be positive integers, a=log2 3, sigma_l=sum_(h<=l)r_h and c_l=2^(l+sigma_l)3^(-sigma_l).
For r_(pt+s)=a_s+Dt, let u=2/3, A_s=sum_(h<=s)a_h, R=sum a_h. Then

    sigma_(pt+s)=A_s+tR+D[p t(t-1)/2+(s+1)t],
    c_(pt+s)=C_s z_s^t Q^(-t(t-1)/2),
    C_s=2^s u^A_s, z_s=2^p u^(R+D(s+1)), Q=u^(-pD).

These are p values of one Chakalov function. Distinct point ratios
u^(D(s-s')) are not in Q^Z by their ternary valuations. The native
P(y)=y application has m=s=p,d=1 and lambda=a.

The natural repair groups d phases using P(y)=y^d for d dividing p,
m=p/d points, no derivatives, and q=Q^(1/d). Point separation remains
valid; P(0)=0 leaves only nonzero-point restrictions. Total dimension
and lambda remain p and a. Its threshold is

    T_(d,m)=(2d/3+alpha)/(2d/3-gamma),
    alpha=(2m+1/d)/(6m^2),
    beta=(2m+3/d)/(6(m+1/d)^2),
    gamma=beta+Z(m+2,m+1)+Z(m+2,m+2).

Using pi^2>9 and the decreasing integral tail,

    Z(a,b)<[1/b^2+1/(ab)]/9,
    z_m=[1/(m+1)^2+1/((m+1)(m+2))+2/(m+2)^2]/9.

The exact upper bounds are:

| p | (d,m) | upper threshold |
|---|---|---|
| 3 | (1,3) | 17200/11913 < 1.444 |
| 3 | (3,1) | 6192/4271 < 1.450 |
| 4 | (1,4) | 9855/7504 < 1.314 |
| 4 | (2,2), (4,1) | 49275/37298 < 1.322 |

All are below 3/2<a. In fact every such encoding with dm>=3 fails.
The inequality T_(d,m)<3/2 is equivalent to
alpha+(3/2)gamma<d/3. For m>=3 use
alpha<=(2m+1)/(6m^2), beta<1/(3m), and z_m. This upper expression
decreases with m and is already less than 1/3 at m=3. For m=2,d>=2
use alpha<=3/16,beta<1/6; the result is less than 2/3. For m=1,d>=3
use alpha<=7/18,beta<1/3; the result is less than 1. The same bounds
keep the denominator positive. All endpoint inequalities are rational.

The script checks 70 encodings through p=12,D=1,3 and the coefficient
identities. The native p=1,2 lower thresholds still exceed 8/5>a.
Failure of this threshold proves neither rationality nor failure of every
other q-series theorem or structured kernel.

## Finite staircase and decimation controls

For r_l=3+floor(l/p), the exact normalized full-prefix determinant has
the following total margins nu-log2 H. Every row pays the full content
and exact terminal source-class divisor.

| p | n=4 | n=8 | n=12 | n=16 |
|---|---:|---:|---:|---:|
| 1 | 42.893 | 287.601 | 876.478 | 1938.892 |
| 2 | 14.153 | 94.966 | 279.214 | 575.144 |
| 3 | 6.501 | 26.848 | 75.083 | 121.193 |
| 4 | 5.801 | 10.902 | 14.085 | -8.112 |
| 6 | zero polynomial | -3.752 | -36.543 | -96.590 |
| 8 | zero polynomial | -8.002 | 171.589 | -108.312 |

The last two rows show why no monotone law in phase count is inferred.
For n>=3 and p>=n+2 the first three rows of the consecutive matrix lie
within the same order-two recurrence and are dependent. The evidence
retains zero polynomials as such, with no fabricated degree or margin.

The decimation I={0,p,...,(n-1)p} pays its full longer prefix through
2p(n-1). The retained domain is p=2,3,4,6,8 and n=3,4,6,8,10, with
both consecutive and decimated indices. At n=10 its total margins are
about 231.7, -150.7, -502.7, -1216.8 and -1999.6 respectively.
These are finite failures of this kernel, not asymptotic barriers.
A word with varying phases still needs a quantitative construction that
uses its complete history; neither this table nor the fixed-theorem
threshold supplies that construction.
