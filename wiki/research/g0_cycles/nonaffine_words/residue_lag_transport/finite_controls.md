---
name: research/g0_cycles/nonaffine_words/residue_lag_transport/finite_controls
desc: "Complete lag and native-cell replay domains, forcing controls and the boundary of the evidence."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/residue_lag_transport/finite_controls

***

The [[research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/_index|shared evidence entry point]]
recomputes the following finite results. Full and quick modes have the
same domains; no cached success warrants a claim.

| Exact domain | Result and scope |
| --- | --- |
| Primitive native words over {1,1+g}, g=2,...,8, K=2,...,10, D>0, one rotation each | 1536 words; 21590 lag/interpolation rows; 18792 admitted, 2798 rejected; 130 admitted proper period drops |
| Same lag domain | 41 words admit a nonadjacent lag although every adjacent interpolation fails; 2349 rows have an admission modulus with a square prime factor |
| K=20,A=32, three 5s and seventeen 1s | All 57 primitive necklaces checked: 42 lag, 14 nonnegative carry, one signed carry; all targets lower the original rank at the same native forcing |
| Higher-prime-power carry lifts | An actual second 5-adic digit failure is repaired; a separate image modulus 65 checks the second prime too |
| Universal-word spacing guard, K=5,A=8 | All seven necklaces enumerated; the source (1,2,1,2,2) refutes the assertion |
| Minus-forcing cell K=7,A=11 | All 30 primitive necklaces enumerated; (1,1,1,2,1,1,4) is the sole admitted cycle in this cell, not a global least minus cycle |

The lag controls include the 3x-1 cycles through 5 and 17, their negative
unit counterparts, the 5x+1 cycles through 13 and 17, native forcing 11,
the prime-186793 source, and the retained binary convolution control.
The minus and negative examples have no eligible two-level lag. The
5x+1 source through 13 has six candidates, two admitted; the source
through 17 has two candidates, neither admitted. Native 11 has three
candidates, all failing. The prime and binary sources have no eligible
two-clock candidates. These failures retain the controls rather than
silently extending an exclusion to them.

The general literal interpolation algebra is also tested on negative
values; its positive descent theorem explicitly assumes a positive source.
Multiplier-five coefficients and forcing are recomputed with that
multiplier. Native changed-forcing sources use their own forcing throughout.
The complete cell never treats q>1 as ordinary admission.

Bounded tap searches, sampled full-support proposals, exact-spacing
repairs and the finite ordinary floor are recorded with their precise
domains in [[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|supplier limits]].
No negative discovery result is enlarged to an unrestricted barrier.
