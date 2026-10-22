---
name: theory/g0_cycles/L897_located_overlap_not_monotone/_proof
desc: |
  Exact half-word tables showing positive first-refinement increments
  at (22,13) for the full mixture and (30,18) for the central fiber.
tags: []
sources: []
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# theory/g0_cycles/L897_located_overlap_not_monotone/_proof

***

Use the definitions on the [[theory/g0_cycles/L897_located_overlap_not_monotone/_index|claim
card]]. Let `n_L=binom(a,j)`, `n_R=binom(a,K-j)`, and let `l_0,l_1`
and `r_0,r_1` count the two halves of the residue interval in the two
located laws. With `d_0=floor(Delta/2)` and `d_1=Delta-d_0`,

\[
 Q(P_1)=\frac{\Delta}{N}
        \sum_j\left(\frac{l_0r_0}{d_0}
                    +\frac{l_1r_1}{d_1}\right).       \tag{1}
\]

This retains the hypergeometric weights exactly: the factor `n_L n_R`
in `p_j` cancels the two conditional-law denominators. At `P_0`,
Vandermonde gives `Q(P_0)=1`.

For `(A,K)=(22,13)`, the conductor is `2599981`, `N=497420`,
and `(d_0,d_1)=(1299990,1299991)`. Exhaustive half-word evaluation
gives the following table. Bits are read in composition order, with
the first bit at position zero.

| j | n_L | n_R | l_0 | l_1 | r_0 | r_1 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 55 | 1 | 31 | 24 | 1 | 0 |
| 3 | 165 | 11 | 77 | 88 | 8 | 3 |
| 4 | 330 | 55 | 163 | 167 | 33 | 22 |
| 5 | 462 | 165 | 224 | 238 | 72 | 93 |
| 6 | 462 | 330 | 230 | 232 | 150 | 180 |
| 7 | 330 | 462 | 164 | 166 | 243 | 219 |
| 8 | 165 | 462 | 77 | 88 | 213 | 249 |
| 9 | 55 | 330 | 32 | 23 | 181 | 149 |
| 10 | 11 | 165 | 7 | 4 | 65 | 100 |
| 11 | 1 | 55 | 1 | 0 | 18 | 37 |

The two product sums are `119172` and `129925`. Therefore

\[
 Q(P_1)=\frac{2599981}{497420}
   \left(\frac{119172}{1299990}+\frac{129925}{1299991}\right)
 =\frac{140322590112394027}{140104585628461300}>1.        \tag{2}
\]

Both singleton fibers occur in the table. The half lengths are odd;
the local conductor in `T` includes every bit, including the last one.
The increase is not an artifact of the unequal interval sizes:
replacing both sizes just for comparison by `Delta/2` gives
`249097/248710>1` as well. That comparison is not used to define `Q`.

For `(A,K)=(30,18)`, take the central fiber `j=9`. Here
`Delta=686321335`, `n_L=n_R=5005`,
`(d_0,d_1)=(343160667,343160668)`, and

\[
 (l_0,l_1,r_0,r_1)=(2509,2496,2506,2499).
\]

Thus

\[
 Q_c(P_1)=\frac{686321335}{5005^2}
   \left(\frac{6287554}{343160667}
             +\frac{6237504}{343160668}\right)
 =\frac{46308990820275318442}{46308822592514664897}>1.   \tag{3}
\]

The integer comparisons `7K>4A` and `2*3^K<=2^A` verify the
strict entropy strip and deep conductor in both examples. The latter
comparison also gives `3^K<2^A`, hence `K/A<log_3(2)`.

The retained checker constructs every half-word carry by
`S(wb)=3^b S(w)+b 2^|w|`. It compares that construction to the
defining sum over increasing positions, checks the exact counts in
the table, and evaluates (2)-(3) as reduced fractions. It never tests
a translated target. The maps applied before counting are exactly

\[
 3^{K-j}\bigl(2S(u)-3(2^a-3^j)\bigr)\pmod\Delta,
 \quad
 -2^a\bigl(2S(v)-3(2^a-3^{K-j})\bigr)\pmod\Delta.
\]

This proves the finite counterexamples. No conclusion for all larger
cells is inferred from them.
