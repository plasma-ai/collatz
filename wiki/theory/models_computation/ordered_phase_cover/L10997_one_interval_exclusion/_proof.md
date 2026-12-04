---
name: theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_proof
desc: Proof with exact scope, original-unit arithmetic, and control checks.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_proof

***

## Published input and its scope

The only analytic input is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's normalized measure]]:
|log_2(3)-A/r|>1/(360r^{143/10}). It consumes Rhin's published
unnumbered Proposition, display (7), p. 160, in *Approximants de Pade et
mesures effectives d'irrationalite* (1987),
[DOI](https://doi.org/10.1007/978-1-4757-4267-1_11).
The [[../library/rhin_1987_pade_effective_measures/proposition|source statement]]
is claims checked, proof not verified; that qualification is retained here.
No asymptotic measure without an explicit threshold is used.

For clarity, L328's normalization uses the certified window
79/50<log_2(3)<8/5 with separation greater than 1/205 from its endpoints.
Outside that window the measure is immediate. Inside, Rhin's height is
H=A>=2 and dividing |A ln(2)-r ln(3)|>=A^{-133/10} by r ln(2),
using (8/5)^{133/10}ln(2)<360, gives the stated strict measure.
The underlying proof of Rhin's Proposition is not reproduced.

## Three signed terms

The weighted identity of
[[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] is algebraic and holds for
this constructed word even without assuming an ordinary source.
It gives gcd(D,C_0)=gcd(D,1-Y^l+Y^d).
Move the three distinct residues 0,l,d to temporal indices j=A^{-1}q mod r.
Their largest cyclic gap G is at least ceil(r/3). Cut immediately after it,
at time s, and set L=r-G. Extend each time to j_ext in [s,s+L].
Up to a common unit the integer representative is

\[
N=\sum_{q\in\{0,l,d\}}\epsilon_q
 3^{L-(j_{ext}-s)}
 2^{\lfloor j_{ext}A/r\rfloor-\lfloor sA/r\rfloor},
\quad (\epsilon_0,\epsilon_l,\epsilon_d)=(1,-1,1).
\]

All powers are nonnegative and gcd(D,N)=gcd(D,C_0).
The last term is a signed power of two while the others are divisible by
three, so N is nonzero. Put delta=A-r log_2(3)>0. Each floor difference
is less than its linear difference plus one. Therefore

\[
 |N|<6\,3^L2^\delta,
 \qquad L\le r-\lceil r/3\rceil.
\]

This is a representative of the original congruence, not a newly realized
cycle or a smaller conductor.

## Infinite tail and exact finite closure

L328 gives delta>1/(360r^{133/10}). Since ln(2)>69/100 and
1-exp(-u)>u/(1+u) for u>0,

\[
 1-2^{-\delta}>1/(523r^{133/10}).
\]

For r>=256, 3^{r/3}>3138r^{133/10}. The base comparison is exactly
3^2560>3138^30*256^399. The thirtieth-power ratio increases thereafter
because ((r+1)/r)^399<9<3^10; at r=256 the first inequality is
257^399<9*256^399. Since
D=3^r2^delta(1-2^{-delta}), these bounds give 0<|N|<D.

For 2<=r<256 the exact sufficient comparison

\[
6\,3^{r-\lceil r/3\rceil}2^A\le(2^A-3^r)3^r
\]

handles 8220 cells with a nonempty allowed interval. The remaining cells,
with their numbers of intervals, are (3,5):1; (4,7):3; (5,8):3;
(5,9):6; (6,11):10; (8,13):10.
The [[research/models_computation/ordered_phase_cover/evidence/_index|finite checker]] reconstructs all 33 words,
all their cyclic numerators and compressed N, proves the gcd identity,
and checks gcd(D,C_0)<D for each. The largest gcd is seven.
These finite comparisons and the infinite tail prove the statement.

## Scope

The positive multiplier 3, offset +1, and D>0 enter both the construction
and the comparison with 2^A-3^r. Negative-offset controls are not excluded.
Neither multiple lift intervals nor arbitrary scale labels are covered.
