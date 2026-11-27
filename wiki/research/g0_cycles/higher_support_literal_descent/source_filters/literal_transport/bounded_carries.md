---
name: research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/bounded_carries
desc: "Small carry span supplies an ordinary maximum-descent consumer, and a positive eight-phase crossed-label certificate escapes a fixed-order cone failure."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/bounded_carries

The [[theory/g0_cycles/L2545_small_carry_ordinary_descent/_index|carry-span-nine theorem]]
proves strict maximum descent for a changed ordinary positive 3x+1
target represented by a nonnegative literal convolution with carry span
at most nine. Its source need not have even or noncoprime totals.
The target must already be integral. All results here are author-recorded.

For span h the positive crossing correction is at most
$\sum_{d=1}^{h-1}3^{d-1}/2^d$. Span seven makes this less than 12,
the spacing of ordinary cycle maxima, which are 5 modulo 12. Span
nine gives 6305/256<36. The theorem excludes possible increases of
12 and 24 using the target's incoming edges and impossible source
maximum residues modulo 9 and 27. This is a rank consumer, not an
existence proof for its certificate.

## A positive bridge across the mixed eight-phase source

The [[research/g0_cycles/higher_support_literal_descent/source_filters/filters|fixed-order positive-polynomial calculation]]
on $w=(1,1,3,1,1,2,1,3)$ gives only source shifts among all 792
positive target words in its (8,13) cell. Signed bridges to a smaller
target were available. Literal label crossings give a positive bridge:

$$
v=(1,2,2,2,1,2,1,2),\qquad c=(3,0,6,3,5,7,4,4),
$$

$$
B=(177/3968,1731/7936,6957/1984,1603/496,
83/62,1437/62,507/31,49932/31).
$$

All eight coefficients are positive. Here D=1631=7*233, both
conductors are 233, and both words are primitive with coprime counts.
The maximum drops from 4741/233 to 4201/233. The formal initial map
has alpha=2887781/1627128 and gamma=-1606267/1627128, whose
denominators are coprime to all of D. Its corrections are

$$
E=(1/2,265/128,-290/729,29/72,-13/54,-58/81,0,0).
$$

Every window, actual source identity, affine incidence and closing
state holds. This is a rational example: the actual maximum comparison,
rather than an application of the ordinary theorem, warrants its descent.

For each target rooting, all 8! permutations p were tested with
$c_j=(j-p_j)\bmod8$ in {0,...,7}. Each rooting has exactly one
nonnegative solution, of span seven. This also excludes every span
below seven for this fixed source and target cycle. A smaller-span
certificate could be normalized by subtracting its minimum carry,
rotating the target prefix and multiplying B by one positive scalar.
It would then appear in the search. The source matrix is invertible,
and lap reduction covers any finite nonnegative shift support.
This exact fixed-pair obstruction is not a uniform coverage claim.

Clearing denominator 7936 gives the integer filter

$$
\beta=(354,1731,27828,25648,10624,183936,129792,12782592).
$$

The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/window_selection|source-first smooth-window decoder]] finds
common core 31, normalization exponent eight, and exactly the target
and carries displayed above without receiving a target argument. The
vector was obtained from the all-label construction, so this independent
decoding check is not a uniform source-only coefficient law.

## Sharp hypotheses and native controls

For m=3, b=1, the rational source 223 and target 133 have phases

$$
X=(37,53,65)/101,\qquad Y=(31,97,49)/101.
$$

They admit the positive dyadic certificate B=(3/16,1,2), c=(1,0,2),
with E=(0,1/2,-2/9). Both conductors are 101, yet the maximum
increases from 65/101 to 97/101. Thus conductor preservation on
rational sources does not replace ordinary integrality.

With the same words and certificate but native forcing b=101, both
cycles become ordinary: (37,53,65) and (31,97,49). Their maxima
increase from 65 to 97 because the additive correction is now 101E.
Thus ordinary positivity without unit forcing is also insufficient.

The complete searches with every positive same-count target and
all carry vectors in {0,1,2} give:

| Native source | Word/carry pairs | Nonnegative cones | Ordinary pairs | Changed ordinary pairs |
| --- | ---: | ---: | ---: | ---: |
| 3x-1 through 5 | 10 | 8 | 8 | 0 |
| 3x-1 through 17 | 6510 | 56 | 21 | 0 |
| 5x+1 through 13 | 90 | 63 | 27 | 18 |
| 5x+1 through 17 | 90 | 27 | 9 | 0 |
| Least 5x+1 cycle 14 | 20 | 18 | 8 | 0 |
| Offset-59 source 121213 | 2520 | 18 | 18 | 0 |
| Negative 3x+1 through -5 | 10 | 8 | 8 | 0 |
| Negative 3x+1 through -17 | 6510 | 56 | 21 | 0 |

The 18 changed ordinary pairs are actual descents from the native
13 cycle to the native 17 cycle. The least native controls do not
acquire lower ordinary returns. The 3x-1 tests have forcing -1,
negative 3x+1 lacks positive maxima, 5x+1 lacks the multiplier-three
residue argument, and offset 59 lacks unit forcing. Coprime totals
never count as a control pass by themselves.

The rational 223 test has 90 pairs, 12 nonnegative cones and three
changed pairs, all conductor-compatible. The mixed eight-phase source
has 38808 pairs and only 24 nonnegative cones, all source rotations,
within span two; its span-seven construction escapes that bound.
The target word (1,2,1,2,1,2,2,2), itself a rotation of v, has eight
nonnegative canonical-label solutions to v, all monomials with span
zero and unchanged height. A nonzero relation does not ensure change.

The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/_index|carry-height evidence group]] checks every
displayed finite cell and complete certificate. The remaining
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/window_selection|whole-source selector]] must obtain a genuinely
changed target with ordinary integrality simultaneously; this page
does not supply that implication.
