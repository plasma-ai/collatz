# Prime/composite applicability, (LOC) locus, and index census

| scope | rung | D | factorization | prime? | ord_D(2) | index |
|---|---|---:|---|---|---:|---:|
| source_code_rung | (5,3) | 5 | 5 | True | 4 | 1 |
| source_code_rung | (8,5) | 13 | 13 | True | 12 | 1 |
| source_code_rung | (19,12) | 7153 | 23 * 311 | False | 1705 | 4 |
| source_code_rung | (27,17) | 5077565 | 5 * 71 * 14303 | False | 1001140 | 4 |
| prose_extension | (46,29) | 1738366812781 | 39409 * 44110909 (divisor certified; cofactor not factored) | False | None | not computed (behind the factoring wall) |
| prose_extension | (65,41) | 420491770248316829 | 19 * 22131145802542991 (divisor certified; cofactor not factored) | False | None | not computed (behind the factoring wall) |
| prose_extension | (84,53) | 40432553845953101497907 | 11 * 3675686713268463772537 (divisor certified; cofactor not factored) | False | None | not computed (behind the factoring wall) |
| prose_extension | (149,94) | 6658797337875234031939788887132653648015943 | 7 * 951256762553604861705684126733236235430849 (divisor certified; cofactor not factored) | False | None | not computed (behind the factoring wall) |

(LOC): 101244 comparisons, 0 mismatches. Off-ladder: 55/95 prime conductors below 2^26 have index > 1.

The prime-field theorem reaches only D=5 and D=13 in the listed rungs, and <2> has index 1 at both. The first order-rich/index-4 rungs, D=7153 and D=5077565, are composite. Every listed later prose rung is composite as well. Thus no listed nontrivial L419 coset is in the theorem's prime-modulus domain; a residue-ring transfer or new prime-rung supply is a separate obligation. Even after such a transfer, a cardinality bound leaves the positions of the exceptional dlogs uncontrolled in anchored windows. The census adds: compositeness by any fixed small prime is one linear congruence on (A,K) via (LOC); the computable prime ladder rungs (D=5,13,139) all have index 1, but off the ladder 'prime => index 1' fails outright, so the prime horn is data-starved, not refuted.
