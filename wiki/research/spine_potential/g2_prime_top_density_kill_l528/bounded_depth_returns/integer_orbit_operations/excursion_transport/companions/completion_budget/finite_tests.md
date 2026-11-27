---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/finite_tests
title: "Exact finite source and guard tests"
desc: "Eight fixed-input reset windows, inverse words and fourteen guard variations with complete future envelopes."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Exact finite source and guard tests

***

## One original convergent pair

The fixed pair is

$$
n=1173343695007,\qquad
m=938243579647=(435n-77)/544.
$$

The eight paired cuts are $(27,23),(35,31),(45,41),(64,60)$,
$(98,94),(137,133),(169,165),(27,24)$. Every input cut is pd
on its complete actual future. Both sources converge, entering the
$1,2$ cycle at clocks $182,253$; their infinite completion coordinates
are therefore unbounded. They do not instantiate the divergent premise.

Exact reset rows become periodic of period two. At $(27,23)$ and
$(35,31)$ the same normalized optimal coefficient is
$1861391421/2327808784$, with gap ratio $8138961802523/266553$.
The later cut continues the same global coefficient and gives no
asymptotic gain.

All eight slope intervals capped at normalized coefficient $9/10$
are nonempty. At $(137,133)$ and $(169,165)$ the unrestricted
ratio has infimum $59049$ only at infinite slope; the capped ratio
is instead attained at $25501473/218$, with respective local slopes
$8/405$ and $1944/5$. Minimizing spread alone can therefore select
an unusable original cost. The capped arrangement keeps both costs.

The exact control $\theta=1,m=n,r=t,a=1$ has zero gaps.
At $\theta=9/10$ its interval is empty. A positive output cycle
also shows that a bounded gap ratio need not bound original normalized
cost when its clock advances.

## Inverse payment of the same endpoints

At each of the eight endpoints, enumerate every positive inverse word
of length at most $32$, including all shorter words. The inverse edges
are $2y$, and $(2y-1)/3$ when $y\equiv2\pmod3$. The latter is
a positive odd integer. No merged paths are discarded.

Maximizing $P(v)$ over this bank minimizes $(y+1)/P(v)$.
Every winning word is replayed forward, and every retained reset slope
is charged against that complete multiplier. Seven banks pass the strict
cap, and six improve the old source multiplier.

At $(27,23)$ the winning source is $658958453743$, with
normalized cost $81707168/145488049$, and the same local gap ratio.
At $(27,24)$ the source is $833994293019$, its word has length
$27$, and its cost is $680893/957946$.
The complete source words, multipliers and enumeration counts are
retained in evidence/assets/inverse_words.json and recomputed.

The bank at $t=45$ fails: its best source is $6507132530961$,
word length one, endpoint $9760698796442$, and cost

$$
\frac{2842053037469811467181}{512468577432534777856}>\frac9{10}.
$$

The explicitly known original $41$-step word does pay the cap.
This repairs that finite test without turning a fixed-depth inverse
search into an all-depth theorem. None of these finite endpoints is a
cofinal growing family.

## Complete future guards

For $r=2,6,13,54,100,270,430$ reconstruct the retained closed
loop $U_r,Z_r$ of length $L$ and its paid ramp $R$. For each
$g=5$ and $g=\lfloor2L/3\rfloor$ use the literal binary lift

$$
w=1^R U_r1^g0,\qquad
n=\operatorname{residue}(w)+37\,2^{|w|},\qquad
m=(17n-15)/32.
$$

These fourteen exact inputs are specified by the parameter manifest
and the retained carry cover. The all-parameter existence proof uses
power-of-two tails; these smaller binary lifts are independently checked
finite witnesses. Their full envelopes use the proved growth cutoff;
no eventual convergence assumption is needed.

For the long guards the complete data are:

| $r$ | Minimum $D_y$ at eligible input cuts before return | $D_y$ at $q=6r+1$ | Selected later offset | Selected $D_y$ |
| --- | --- | --- | --- | --- |
| 2 | 33 | 11 | 185 | 0 |
| 6 | 105 | 57 | 136 | 6 |
| 13 | 231 | 141 | 266 | 4 |
| 54 | 969 | 634 | 923 | 4 |
| 100 | 1797 | 1185 | 1736 | 9 |
| 270 | 4857 | 3226 | 4572 | 15 |
| 430 | 7737 | 5146 | 7123 | 3 |

The direct selector scans later globally pd input cuts of depth at most
five, accepting only $D_y\le15$ and
$K_m(t)/K_n(t)\le9/10$ on the same original pair.
All fourteen cases pass by offset $L+g+512$.
The last selected input and output have $9089$ and $9088$ bits.
The baseline five-one guards select $q$ and have $D_y(q)=0$.

The preset replacement $L+g-5$ fails the target envelope bound at
$r=270$, where $D_y=32$. In the $r=430$ baseline its input
depth is five but $D_x=24$, so it is not pd. Adaptive future-sensitive
selection is doing mathematical work even in these finite cases.

At the old $q$ cuts every length-$h$ inverse word has multiplier at
most $(3/2)^h$. Comparing this with the required source multiplier
gives the exact necessary lengths
$49,47,98,362,727,1880,2865$.
Every length-$32$ bank fails before enumeration. The longer known
original word still pays its source cost.

On the seven baseline fixtures $D_y(q)=0$, while ceilings of the
base-two logarithm of L4561's mandatory three-gap ratio are
$22,8,16,40,108,243,312$. The changed guards give the same rounded
values. These are exact finite lower bounds, not a proved asymptotic
growth law.

## Completion-only control and interpretation

The formal control retains shifted starts $4\cdot2^{4304},2^{4304}$,
the exact all-stage quadratic identity of L4562, and first literal
parity failures $1428,3808$. The executable verifies the integer
growth inequalities and a finite polynomial sample; the symbolic proof,
not that sample, gives the universal size conclusion.

The source-conditioned tests show that the proposed finite constructions
can be checked and sometimes repaired. They give no uniform supply along
one divergent H2 history. The surviving task is arithmetic cofinal
endpoint selection with the same strict original budget. The formal
failure rules out only the listed relaxed premises.
