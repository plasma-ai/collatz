---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/controls
desc: "Exact finite domains, retained and native witnesses, positive and negative controls, and limitations on ordinary unit coverage."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/controls

***

All native controls use their stated forcing, not the unit forcing
of L526. For example59,281 and233 absorb factors of D; b=Q=1 cannot
use that aid. Coprime totals are included throughout.

## Full-D join and local radius

The branch constructor uses all actual-value band centers, radii1 and2,
and the complete modulus abs(D)/gcd(abs(D),abs(bQ)). It finds seven
retainedQ13 classes at radius one and eight at radius two; neither radius
returns a nontrivial retainedQ1 class. A displayed radius-one height is

    (1,1,2,2,3,4,4,5,5,6,7,7,8,7,6),

with C_h=119173934=638*186793 and r_0=638. The primitive target
(319,485,367,557,421)/13 has word(1,2,1,2,2). All rows close and
the original primitive rank drops, but conductor13 remains.

The radius-one search succeeds on every nonleast primitive native class
in each complete cell below. The enumeration excludes classes whose every
phase is divisible by b, since those are scaled unit classes rather than
primitive native forcing examples.

| Forcing b | K | A | Primitive native classes | Nonleast successes |
| --- | --- | --- | --- | --- |
| 59 | 6 | 10 | 6 | 5 |
| 281 | 4 | 11 | 5 | 4 |
| 233 | 8 | 13 | 15 | 14 |

The least class of each cell is terminal within this target scope. For
ordinary5x+1, word115 with phases(13,33,83) returns word133 with
phases(17,43,27); h=(1,1,3),C_h102,D3,r_0=34 gives one clock.
All319 reported branch witnesses are independently recalculated by
integer numerator iteration, original-clock rows, exact valuations,
conductor and primitive rank. This is separate arithmetic replay by the
author, not an independent mathematical review.

The conditional radius census enumerates all compositions with3<=K<=9
and3^K<2^A<4^K, reducing rotations and repetitions. Of3506 primitive
sources,3481 have a nontrivial lower same-count target whose conductor
divides the source's conductor. Of those,3289 admit radius zero and192
radius one under the anchored convention. The25 without an eligible
target are outside this conditional coverage question. None of these
counts proves existence on an ordinary positive unit source.

The native(17,27),b5 example in L10596 refutes the radius-one inference:
the complete lower-target census leaves one class and its least height
oscillation from the band is three. Radius two closes that target. This
separates the finite small-census observation from a universal assertion.

## Minimum and majorant controls

The balanced minimum constructor succeeds on115-to-133 and several
nonleast native controls. It fails on133, least offset59, and the two
positive3x-1 controls, as well as on the entire hard native instance
where the complete unbounded-shift membership test proves the stronger
failure. The commensurate offset59 minimum fold explicitly retains a
denominator five. Packet sorting likewise loses individual admission on
ordinary5x+1.

The combined full-D/signed constructor has exactly the following displayed
successful first tests; its remaining tested inputs have no certified return
in the stated radius.

| Original source | Final Q | Radius | Closed target | Largest signed bound |
| --- | --- | --- | --- | --- |
| 3x+5 through347 | 1 | 2 | 3x+5 through643, same class as187 | 12429/4<3397 |
| Retained word(1^12,2,3,7) | 13 | 1 | word12122 | 45416827739/310823552<2188171493/2428309 |
| 5x+1 through13 | 1 | 1 | word133 | 215/4<83 |
| Nonleast offset59 word111115 | 1 | 1 | word121213 | 3493/4<1399 |

The failed combined scopes are hard native radius one, retainedQ1 radius
one, multiplier-five133, least offset59, and both positive3x-1 controls.
The replay checks55 target records from the minimum and combined
constructors and42 source-bound or primal/dual certificates. Repeated
records are not independent cycle classes or evidence of coverage.

## Sign and control scope

Positive3x-1 controls through5 and17 have words(1,2) and
(1,1,1,2,1,1,4). Their native ordinary equations and seams are checked.
The latter's known shorter period-two control is not representable at
fixed counts with original length seven; fixed-clock failure does not
exclude every lower-rank return. Negative3x+1 cycles through-1,-5,-17
are checked by literal sign conjugacy, including valuations and the seam,
not treated as density or formal2-adic controls.

The generic positive-inverse rank consumer works on these controls too.
Thus the missing unit-specific step cannot be positivity alone, an
even-even restriction, polynomial membership, or the existence of source
rotations. It must force full-D ordinary admission and useful rank together
from one positive ordinary source with unit forcing.
