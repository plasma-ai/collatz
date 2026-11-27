---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/table_comparison
desc: Complete finite table arithmetic separates local binary incomparability from global prefix-freeness and keeps the exact Haar normalization.
tags: []
sources: []
created: 2026-10-27T04:09:00Z
updated: 2026-10-27T04:13:59Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/table_comparison

***

The displayed finite tables are from
[[../library/applegate_lagarias_2003_total_stopping_time/_index|Applegate and Lagarias]],
Definitions 3.1--3.3, Tables 1--2, and the proof of Theorem 3.1. The binary words there are already
in inverse order. Printed ternary numerals reverse the digit order used for
the prefix code, so they form a suffix code when read conventionally.

Write mu for probability Haar measure on Z_3 and nu=(3/2)mu restricted
to units. For a ternary row a modulo 3^(ell+1) carrying a word of actual odd count p
and length s, its contribution to the selected pruned unit-Haar mean is

    [3/(2*3^(ell+1))] [3^p/2^s]
       = 3^(p-ell)/(2*2^s).                            (7)

The actual p is essential; some Table 2 words have p<ell.

| Quantity | Table 1 | Table 2 |
|---|---:|---:|
| Displayed ternary rows | 12 | 36 |
| Total unit-Haar row mass | 1 | 1 |
| Distinct binary words | 7 | 41 |
| Global binary union prefix-free | yes | no |
| Binary union Kraft sum | 3659/4096 | 11965/8192 |
| Unit-Haar selected clock sum | 6805/8192 | 199861/196608 |
| Unit-Haar maximum selected clock | 6805/8192 | 13247/16384 |
| Largest individual clock | 3/2 | 9/4 |

The exact path replay passes on every row, the ternary cells are disjoint
and cover all units, and each Table 2 pair is binary-incomparable. Nevertheless
its clock-sum mean exceeds one. For example, the union includes both 1 and
11, from different ternary cells; within-row incomparability does not exclude
that collision. Table 2's larger-clock singleton choice has mean below one,
so Table 2 alone is not the singleton counterexample. The proposed singleton
bound is refuted by the explicit residue selectors in
[[theory/spine_potential/L1555_adaptive_inverse_mean_bound/_index|L1555]].

If the sums in these two tables are extended by zero to nonunit endpoints, their
full-Haar means are 6805/12288 and 199861/294912, respectively. Both are below
one. The claim of a violation by Table 2 is specifically for the normalized
pruned-unit fixed-code formulation, whose global-prefix bound is also one.
The full-Haar adaptive mean bound is separately refuted there.

These computations use the displayed table rows. The nearby transcription
prose says 42 trees and max-weight four for Table 2, whereas its displayed
rows number 36 and include ell=5. This work does not rely on that prose,
decide whether the discrepancy originates in print, or alter the source.

The guaranteed ones-ratio being below log(2)/log(3) does not mean that every
path supplied by the certificate has clock below one. Table 1 supplies word
1 with clock 3/2; Table 2 supplies word 11 with clock 9/4. For example
I_11(17)=7. Those are actual positive integer descents from the endpoint.
They still need to beat the original incoming clock A_t to improve completion.


The numeric row inputs are retained in evidence/table_codes.json. The local
evidence checks all path guards, conductor moduli, partition masses, binary
prefix relations and every displayed mean directly from those rows. No claim
uses the much larger certificate reported elsewhere in the source.
