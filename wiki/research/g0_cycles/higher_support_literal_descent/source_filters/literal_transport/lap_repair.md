---
name: research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/lap_repair
desc: "One rational split across a source lap repairs the formal projection exactly when actual target conductor containment holds, including the fixed-label 79 example."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/lap_repair

The [[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|finite-lap criterion]]
separates actual target arithmetic from the displayed affine map.
For a fixed nonnegative rational convolution B and fixed complete target,
a finite-support realization with dyadic affine slope and translation exists
if and only if the target conductor divides the source conductor. One extra
atom suffices. All standing is author-recorded, tier 0.

## What lap reduction preserves

For source counts (K,A), a finite family beta reduces to
$B_t=\sum_n\beta_{t+nK}2^{-nA}$. Every convolution window, actual weighted
source sum and crossing correction depends only on B. In particular the
target and its original rank are unchanged.

Every nonnegative dyadic B can be realized by integer beta: move each
nonzero residue t to t+nK for n large enough that $2^{nA}B_t$ is an
integer. Conversely integer beta has dyadic lap reduction. Arbitrary rational
B does not acquire this property merely by adding laps.

The formal slope depends on $\sum_s\beta_s m^{-s}$, which is not
lap-invariant. On the native 3x-1 cycle (5,7), beta_0=1 and beta_2=8
have the same reduced B=(1,0) and zero carries, but their formal maps
are z and (8z+5)/9. The precise repair exploits this freedom, rather
than treating large support as a new actual target.

## Fixed-label repairs at 79 and seven

The complete source words, target words and carries are the entries
named by G=497 and G=91 in `evidence/assets/convolutions.json`.
The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/convolutions|joint-projection calculation]] records their original
coefficient and projection defects. The finite-lap recipe reconstructs B
exactly, chooses a positive residue, and solves the dyadic congruence of
L2544 without changing the target or the label permutation.

| Source | Split residue and extra shift | Support | Original joint bad factor | New joint bad factor | New coefficient bad factor |
| --- | --- | ---: | ---: | ---: | ---: |
| G497, unrepaired labels | 95 and 197 | 103 | 79 | 1 | 39263=497*79 |
| G91, joint cancellation | 169 and 343 | 175 | 1 | 1 | 91 |

The G497 target remains the primitive-17 denominator-five cycle,
compared to the original primitive-102 source. The selected dyadic
grid has denominator $2^{160}$. The G91 target remains primitive 29,
compared to the original primitive-174 source; its grid denominator
is $2^{278}$. The deterministic recipe reconstructs the exact split,
alpha and gamma from the retained inputs, so no large split numerator
or cached success file is required.

The modular contradiction $F_w(8)=0$, $U(8)=1$ modulo 79 remains
valid for coefficientwise 79-integral solutions. Neither the reduced B
nor the repaired beta is coefficientwise 79-integral. Cancellation after
evaluation at the actual source gives the dyadic projection. Thus changing
support and its formal slope escapes that coefficient condition, without
refuting the condition at its stated scope.

## Compact native success and failures

For native 5x+1, source 115 has phases (13,33,83), target 133 has
phases (17,43,27), and zero carries admit B=(4/5,0,64/5). The split
$\theta=5/192$ at residue zero gives

$$
\beta_0=187/240,\quad \beta_2=64/5,\quad\beta_3=8/3,
\qquad \alpha=21/16,\quad\gamma=-1/16.
$$

Every window is unchanged, the entire formal return closes, and the
actual maximum drops from 83 to 43. The coefficient denominator still
contains the determinant prime three, although the projection is dyadic.

By contrast, 133 -> 223 at zero carries has B=(2/3,8/3,0),
alpha=6/5 and gamma=-1/15. The target phases are (61,77,97)/3.
It is positive, closed and lower in maximum, but not ordinary. No finite
lap realization can repair its projection, because three does not divide
the source denominator one. The least native 5x+1 cycle 14 likewise
admits a positive cone to 23 with target denominator seven, which is
an equally sharp failure of the necessary conductor condition.

## A retained period-fifteen target

For $w=(1^{12},2,3,7)$, D=2428309=13*186793 and q_source=D, take

$$
v=(1,1,2,2,2)^3,\qquad c=(0,2,1,0,2)^3.
$$

The primitive target phases are (283,431,653,493,373)/13. With
d=72589770787 and

$$
(b_0,b_1,b_2,b_3,b_4)=
(52843054016,17645523296,108799422656,286994606336,212204507136),
$$

the exact positive coefficient law is $B_{r+5l}=256^l b_r/d$.
Its denominator is coprime to all of D. The finite-lap recipe also
gives alpha=247874311/67108864 and gamma=-14654713/67108864.
The primitive source is not repeated in comparing ranks 15 and 5.

The complete small-carry search on this source tests all 35 positive
primitive period-five targets of total eight, repeated three times, and
all 1366 carry permutations in {0,1,2}. Of 47810 pairs, 480 have
nonnegative coefficients. All 480 are integral at D, but none has
entirely dyadic reduced coefficients. Primes outside D obstruct that
optional stronger coefficient class, not literal closure or conductor
inheritance.

## Evidence and remaining input

The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/_index|exact replay]] groups `lap-repair` and
`window-search` run the stated constructions and finite cells. They use
integers and rational arithmetic, verify the entire literal and affine
return, and retain the native controls with their actual forcing.

The theorem removes a fixed target's formal projection defect exactly
when its conductor was already compatible. It does not make the
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/window_selection|ordinary target-selection congruence]] automatic.
No uniform construction of a changed target on a least ordinary source
is inferred from these rational successes.
