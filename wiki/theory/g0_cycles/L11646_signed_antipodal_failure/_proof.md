---
name: theory/g0_cycles/L11646_signed_antipodal_failure/_proof
desc: "A complete signed antipodal bank misses an existing smaller native cycle of the same conductor. Exact proof and finite verification scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11646_signed_antipodal_failure/_proof

***

Reconstruct the displayed source from its carry and determinant. The exact
row replay gives the stated extrema and primitive counts, with unit conductor
14303. At an equal-count half cut the half carry difference is divisible by
2^27+3^17, which is the plus-linkage condition. The retained checker tests
this divisibility at an actual cut, not just parity of the total counts.

Enumerate all 34*6*2 nonzero candidate expressions, take their odd parts and
deduplicate. There are exactly 352 distinct positive odd seeds. Literal
iteration with first-repeat detection and reconstructed return words gives:

| seeds | primitive period | maximum | unit conductor |
| ---: | ---: | ---: | ---: |
| 6 | 1 | 14303 | 1 |
| 65 | 34 | 36714175 | 14303 |
| 103 | 68 | 4033973023 | 14303 |
| 178 | 1092 | 2570731 | 14303 |

The first row is the distinguished fixed point, the second is the source,
and the last two have larger period. None is an admitted rank decrease.

For the non-antipodal pair (3,29), the exact seed is 8148011. Its literal
transient has length 129 and its return cycle has word
(2,2,1,2,1,2,1,2,1,2,1,1,1,3,1,1,3), up to rotation, minimum 1157285,
maximum 6435619, primitive period 17 and unit conductor 14303.
This proves availability of a smaller target in the same conductor class.

The computational proof is the exhaustive finite replay in
`wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/pair_seeds.py`,
using `util/seed_banks.py`. It checks the source word, all distinct seeds,
all exact return words, the basin counts, the non-antipodal expression and its
transient. A trajectory guard exhaustion is failure, not a negative result.
This native control refutes neither the unrestricted all-pair supplier nor
ordinary-source coverage.
