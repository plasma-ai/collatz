---
name: theory/models_computation/L8001_matched_family_renewal_obstruction/_proof
title: "Proof of the matched-family renewal obstruction"
desc: "Mod-three restrictions, the changed final exponent and failed rephasing."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# Proof of the matched-family renewal obstruction

***

This proves [[theory/models_computation/L8001_matched_family_renewal_obstruction/_index|L8001]].
Each reduced source and target denominator divides D, which is coprime to 3.
Congruences modulo 3 therefore make sense. The incoming source equation gives
x_0=(-1)^{a_n} modulo 3. If a_n were odd, y would be divisible by 3 and
could not be a cycle point. Hence a_n is even. Then
y=(-1)^{v+1} modulo 3, while the target's incoming equation gives
y=(-1)^{a'_n}. Thus a'_n=v-1 modulo 2, and d=a'_n-a_n-v is odd. Its
assumed nonnegativity makes it positive.

The first-word calculation of
[[theory/models_computation/L8000_native_binary_neighbor_branch/_proof|L8000]]
works unchanged in the odd-denominator ring: offsets before the relevant
divisions are even, and v<q supplies the exact final valuation. Since s is
integral and Ds+1=2^beta, the parameter s_* is integral and satisfies

\[
Ds_*+1=3^n2^{\beta-E}.
\]

For beta>E, s_* is odd. The endpoint is y+Q_*s_* with
Q_*=2^{E-a_n-v}. The decoded cycle has width Q'=2^{E-a'_n}, so
Q_*=2^d Q'. Its parameter is p=2^d s_*. In particular p is even and
Dp+1 is odd, outside the required congruence modulo 2^E.

The first n-1 target exponents still occur. Before each such division the
perturbation is even relative to the old odd quotient. Just before the last
division the numerator is

\[
2^{a'_n}y+3^n2^d s_*.
\]

Because d<a'_n and s_* is odd, its exact valuation is d. This proves the
specified changed final exponent and the endpoint

\[
z_2=2^{a'_n-d}y+3^n s_*
   =2^{a_n+v}y+3^n s_*.
\]

The full two-block excursion charge follows by using L8000's prefix formula
for the concatenated actual word; this endpoint alone is not a height bound.
Relative to the starting value x_0+Qs its leading affine multiplier is
3^{2n}/2^{2E-a_n}, which is not forced below one.

For rephasing, write A'_j=a'_1+...+a'_j, A'_0=0. After j steps, 1<=j<n,
the offset from the target phase equals 3^j Q'p/2^{A'_j}, and that phase's
native family width is 2^{E-a'_j}. The required parameter is therefore

\[
p_j=\frac{3^j p}{2^{a'_n+A'_{j-1}}}.
\]

Its valuation is d-a'_n-A'_{j-1}<0. Repeating the target presentation R>=2
times instead increases its width by 2^{(R-1)E}; its parameter would be
p/2^{(R-1)E}, also nonintegral since v2(p)=d<E. These conclusions concern
the specified rephasings and repetitions, not arbitrary later words.

## Exact tests and scope

The rational words (1,2,1,2,3,2) and (1,2,1,1,1,5,2) both have
matched-width decoded neighbors, so the statement has nonvacuous rational
instances. Their full cycle heights go in opposite directions, as recorded
in [[research/models_computation/native_seam_return/source_decoder|the decoder witnesses]].
The parameter-domain failure holds in both.

For comparison, the production-five integer source at 33 has word (1,5,1),
D=3, and a decoded neighbor 17 with word (1,3,3). Its cycle maximum falls
from 416 to 216. With beta=8, s=85 and s_*=83, the native trajectory is

\[
5473\ \xrightarrow{(1,6,1)}\ 2673
 =17+16\cdot166\ \xrightarrow{(1,3,1)}\ 10443.
\]

The full two-block maximum is 68416. The target parameter 166 is even;
the two rephased parameters have denominators 4 and 8. Thus even genuine
integer cycle descent together with the first native branch does not give
automatic renewal. This control does not refute an integer coefficient-three
selector using additional structure.
