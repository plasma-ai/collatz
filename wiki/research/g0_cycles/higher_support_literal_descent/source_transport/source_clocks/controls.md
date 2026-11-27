---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/controls
desc: "Ordinary and rational controls for closed clocks, dyadic intermediate repair, and composition against the original conductor and rank."
created: 2026-10-28T18:42:29Z
updated: 2026-10-28T18:42:29Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/controls

***

The [[theory/g0_cycles/L10592_closed_source_clock/_index|closed-clock consumer]]
is tested on literal ordinary controls, with their actual multiplier and
forcing. Let q be the original reduced conductor, select odd Q dividing q,
anchor the source word at a least phase, and try every integer root in
[Qx_min,WQx_min]. At each phase require Qx_i<=r_i<=WQx_i. The finite
tests use W=2 and4, require complete return after K clock steps, reject
one-phase targets, and demand maximum below the original maximum.
These are sufficient finite tests, not a universal window assertion.

## Direct clock tests

| Original source | Width-two result | Scope |
| --- | --- | --- |
| Retained (1^12,2,3,7), q=2428309, Q=13 | Root131; primitive15-cycle, maximum1853/13 | Cancels186793, retains13; L10593 gives the full certificate. Width4 also gives six period5 classes. |
| 5x+1 through13, word115 | Root17, clock(17,43,108), h=(0,0,2), target(17,43,27) | Ordinary maximum43<83, same primitive period3; D=3 is tested in full. |
| Offset281, word5123, ordinary maximum197 | Anchor at19, root25, clock(25,178,274,173), target(25,89,137,173) | Ordinary maximum173. Width4 also gives(41,101,73,125). |
| 5x+1 through17 and through1 | No accepted lower return | Terminal same-count controls, not excluded by their coprime totals. |
| 3x-1 through5 and17 | No accepted same-count lower return | The smaller period2 cycle cannot be a return at length7; actual-arc surgery can reach it outside this clock scope. |
| Offset59, word121213 | No accepted lower return | Least native same-count control. |

The negative 3x+1 cycles are the exact negatives of the two 3x-1
cycles, with the same words and exponents. Every source and target row,
including its seam, is recomputed. Positive comparisons for b>0 are not
silently applied to these negative-forcing controls.

## Dyadic intermediate states are necessary for the tested repair

On word1111125114, q=Q=269, the integer root347 gives a closed dyadic
clock with heights

    (0,0,0,1,3,4,3,-1,0,2).

It decodes the five-cycle(347,655,1117,905,373)/269, word11232,
repeated twice at the original counts. Multiplying the clock by2 gives
the integer vector

    (694,1310,2234,3620,5968,11104,10480,1117,1810,2984).

Every row now has forcing269*2^(h_i+1). The earlier negative height
was an intermediate dyadic denominator, not a target odd denominator.
At width2, an integer-intermediate restriction finds no lower return;
allowing dyadics finds five classes, four of period5 and one of period10.
Width4 finds fourteen period5 classes and one period10 class. Original
rank and maximum are unchanged by normalization of the clock.

## Compose against the original conductor and rank

Intermediate rational bands need not retain original integrality. Select
the final modulus Q from the original source conductor, not the current
band conductor. Likewise compare the final maximum with the original M.

The retained first band has conductor186793. Taking Q=13 is permitted
because13 divides the original conductor. At width2 the first band gives
eight target classes: seven of period5 and one of period15. The second
band gives seven period5 classes. Introducing13 relative to an intermediate
conductor does not violate final conductor containment.

For 5x+1 through13, the rational band223 has phases(61,77,97)/3.
Its clock(27,34,43), h=(0,1,0), gives ordinary target(27,17,43).
Maximum43 exceeds the band maximum97/3 but is below the original83.
For offset281, the second band has conductor7. Its width2 clock recovers
the ordinary maximum125 target, and width4 also recovers maximum173;
both are below the original197. Terminal offset59 and multiplier-five
controls still have no accepted lower output.

For a hypothetical ordinary unit source, Q=1. Every closed final clock
then has integer target phases, regardless of intermediate band denominators.
If a band folds to shorter primitive period, the final target's period
is at most that period, hence at most the original K. To express the full
original-determinant forcing certificate, repeat a shorter target to the
original counts and apply L10592. The source rank is never repeated.

As a further finite calibration, all primitive ordinary classes at
(b,K,A)=(59,6,10),(281,4,11),(233,8,13) are enumerated. Their class
counts are6,5,15. Each of the23 nonleast classes supplies at least one
lower native return in the width-two dyadic test. This is a finite
observation. The least controls show why no offset-uniform supplier
follows from the return equations alone.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence/_index|exact replay contract]]
keeps all input words and finite bounds. The intended positive unit
supplier remains open at
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/_index|valuation-consistent full-determinant nonrotation branch selection]].
