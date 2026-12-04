---
name: theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_proof
desc: "Proof retaining the exact word, hypotheses and remaining consumers."
tags: []
sources: []
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:22:44Z
---

# theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_proof

***

## One common integer compression

Use the specific P of [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|the band representation]],
with all original numerators C_i and D. No normalized or filtered input
is substituted for the original unit injection. In the twisted ring
R=Q[Y]/(Y^r-1/2), the coefficients of 4PQ are integers and, writing
B=||Q||_1>0, each has absolute value at most 4B. The zero filter has
zero compression and is excluded from the strict upper-bound assertion.

Let f_j=floor(jA/r). The full-conductor root theta modulo D satisfies
theta^r=1/2 and theta^A=1/3. Hence theta^(q_j)=3^(-j)2^(f_j),
and C_0=3^(r-1)P(theta) modulo D. With the first L coefficients zero,

\[
N\equiv3^{r-1}2^{-f_L}H(\theta)
 \equiv4\,2^{-f_L}C_0Q(\theta)\pmod D.
\]

All divisions here are by units modulo the full odd D, which is prime
to three. Original ordinary integrality D|C_0 gives D|N. Filtering need
not preserve gcd(D,C_0); that stronger assertion is not used.

The padding is fixed once L is fixed. A minimal containing arc may change
its cut with Q and must not silently replace this single linear functional.

## Size without a sign assumption

Put delta=A-r log_2(3)>0. The floor difference is less than
(j-L)A/r+1. The triangle inequality, with a harmless factor-three
overestimate for the padded endpoint, gives

\[
|N|<8rB\,3^{r-L}2^\delta,
\qquad
\frac{|N|}{D}<\frac{8rB}{3^L(1-2^{-\delta})}.
\]

The elementary normalization of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective measure]]
gives 1-2^(-delta)>1/(523 r^(133/10)), and therefore the claimed
4184 B r^(143/10)/3^L bound. The imported source is Rhin (1987),
unnumbered Proposition, display (7), p.160,
[DOI](https://doi.org/10.1007/978-1-4757-4267-1_11).
Its statement is claims checked and its proof is not verified here.
This qualification remains; the present proof does not reconstruct the
analytic measure. The normalization uses ln(2)>69/100 and
1-exp(-u)>u/(1+u), as in the sparse endpoint argument.

Write n=floor(log_2 r). From 3^50>2^79,
3^(10(n+1))>r^(79/5). For B<=r the ratio is below
4184/sqrt(r)<1 at r>=2^25. For B<=512 it is below
4184*512/r^(3/2)<1 at r>=2^15; squaring at that endpoint gives
(4184*512)^2<2^45. The inequalities persist as r increases.

For L=26(n+1) and B<=2^L, the same integer inequality gives
(3/2)^L>r^(754/50). The ratio is below
4184 r^(-39/50)<1 for r>=2^16 because 4184^25<2^312.
All stated windows have length less than r in their ranges. A nonzero
multiple of D cannot have absolute value below D, proving the consumers.

## Valuation nonvanishing and native controls

For any specified integer or dyadic coefficients H on a temporal arc
[s,e], consider its exact terms
H_(q_j) 3^(e-j) 2^(f_j-f_s). A unique smallest 2-adic or 3-adic
valuation implies that their sum is nonzero by the ultrametric inequality.
For v_2 the denominator valuation must be included; a dyadic denominator
has v_3 zero. If the last d padded coefficients vanish and the preceding
coefficient is a 3-adic unit, then v_3(N)=d exactly. These are sufficient
conditions, not a classification of all nonzero compressions.

The valuation assertion applies equally with the actual odd multiplier
in a native control. It does not exclude a cycle alone. The original
unit divisibility, positive 3x+1 band representation and the stated size
comparison are the exclusion consumer. The complete 3x-1 cycles through
5 and 17 and 5x+1 cycles through 13 and 17 retain their native offsets,
positive odd integer phases, and non-strict full-conductor size checks.
Terminal one, rational 19/5 and noncoprime rational 5/7 are distinct cases.
No smaller ordinary unit cycle or arbitrary-height cost follows.
