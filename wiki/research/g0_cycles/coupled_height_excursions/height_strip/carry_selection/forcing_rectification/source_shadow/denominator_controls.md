---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/denominator_controls
desc: "Own-denominator signed transfer fails, while a large ordinary-sum control retains a signed target and lacks a positive unit half target."
tags: []
sources: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:50:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/denominator_controls

***

For a positive 2t-word of total 2a, write
D=2^a-3^t, M=2^a+3^t and gD=gcd(D,rho(w)), gM=gcd(M,rho(w)).
All source words below are primitive, have odd t and changing absolute
half-height, and satisfy a<2t. A D-full word has least positive forcing
d=M/gM and ordinary unit-scaled S, while U can be nonordinary.

[[theory/g0_cycles/L7919_own_denominator_signed_rectification/_index|The own-denominator signed supplier is refuted]]
by forcing 49. These additional exact controls retain their actual forcing:

| d | start | t,a | signed -3 half cycles at d | unit minimum cutoff |
|---|---|---|---|---|
| 59 | 149 | 3,5 | 2 | 5 |
| 2741 | 2219 | 9,17 | 27 | 1 |
| 49 | 25 | 11,19 | 0 | 3 |
| 193 | 91 | 25,42 | 0 | 4 |
| 3787 | 379541 | 29,46 | 0 | 386 |
| 1091 | 77213 | 41,65 | 0 | 1192 |
| 439 | 4513 | 63,100 | 0 | 205 |

Every listed positive unit half cell is empty. Since gcd(d,D)=1, the
positive half cell is also empty at the source forcing. The signed counts
are distinct cycles up to rotation, not counts of selected positive roots;
for example forcing 59 has six qualifying roots on two cycles.

For positive forcing f, any positive half cycle has minimum m satisfying
2^a*m^t<=(3m+f)^t. Exact bisection gives the complete finite start cutoff.
For signed -3y+f and odd t, every cycle has a positive phase 0<y<f/3,
as proved in L7919's refutation. Iterate exactly t steps from every such
odd start and retain both the sign and total a. These two complete decision
procedures do not depend on arbitrary orbit caps.

The M-full mirror controls (d,start,t,a)=(125,899,37,59) and
(251,1445,25,40) have ordinary unit-scaled U and nonordinary S. Their
positive half cells are empty both at unit forcing and at their actual
forcing; the actual-forcing minimum cutoffs are 6220 and 7985.

Complete numerator matching in (11,19) gives 1725 D-full and 694 M-full
primitive changing-height necklaces. The least missing M cofactor is 49,
and precisely its necklace fails the signed supplier. All M-full necklaces
have missing D factor 347141. The achievable divisors of M for signed
half numerators are

    1,5,7,35,49,245,343,409,1715,2045,2863.

The matcher enumerates every half-word total split, groups by numerator
residue, rejects repetitions and reduces by rotation. It checks matched
full numerators with guards active under optimization.

Exact trial division proves D=347141 at (11,19) and
D=3550757901661 at (25,42) prime. For either empty unit half cell,
every half numerator is coprime to D, so the least positive forcing that
makes any positive half word ordinary is exactly D. This gives pointwise
lower bounds. It does not prove an arbitrary-coefficient asymptotic
polynomial obstruction. Nor do finitely many changed-forcing failures
exhaust every possible source-dependent rectification.

## Large sum construction

[[theory/g0_cycles/L7920_large_ordinary_sum_control/_index|The large ordinary-S witness]]
has (t,a)=(559,886), source minimum greater than 3375, every |U|>19/10,
and missing ordinary-U denominator M/247. Its complete unit half cell is
empty. Thus adding these magnitude conditions to ordinary S does not
repair the unit supplier. This is a rational unit source, not a
counterexample to the full ordinary-unit antecedent.

The construction uses a graph of states (S,H), with S odd and
outgoing S'=odd(3S+1+2^H). Its exponent alpha is the exact valuation;
allow H' when alpha+H'-H>=1. An odd loop with an edge alpha>H
permits the two-sign half-height construction in L7920. The retained
arrays suffice to replay it; a large search is not needed for verification.

Its actual signed target word (1^554,4,1,1,2,324) is ordinary for
-3y+d. It therefore does not refute the signed supplier on the subclass
that admits it. The positive unit target is the missing conclusion.

## Controls and remaining premise

Negative unit cycles through -1,-5,-17 have primitive (odd,shortcut)
periods (1,1),(2,3),(7,11). Positive 3x-1 cycles through 5 and 17
have (2,3),(7,11); positive 5x+1 cycles through 13 and 17 have (3,7).
The checker retains signs and multipliers. None has the original primitive
positive even-even odd-half antecedent. This is a scope check, not evidence
that a new intermediate lemma distinguishes the unit map.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/_index|the exact source-shadow evidence]] reconstructs the controls and proves the declared finite results.
The missing sufficient premise remains BOTH ordinary modes from one
closed positive literal unit source, used to select a legal full-D endpoint.
