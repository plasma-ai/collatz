---
name: theory/g0_cycles/unit_support/L7878_signed_product_control_classification/_proof
desc: |
  Author argument with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7878_signed_product_control_classification/_proof

***

## Sources and exact conditional counts

Every row is reconstructed from $m n+c=2^a n_{\rm next}$; sources
have the following meanings. T1 is the trivial positive unit-3 cycle.
M5 and M17 are the negative unit-3 cycles starting at five and seventeen.
F13 and F17 are the positive unit-5 cycles starting at thirteen and
seventeen. R47 is the unit rational word $(1,1,1,4)$ cleared to the
integer offset-47 cycle $(65,121,205,331)$; its ratios are unchanged.
P-prefixed sources are initial segments of the ordinary positive
unit-3 orbit from the indicated integer. P7 full includes all six
distinct row inputs $7,11,17,13,5,1$, ending at one again.

| Source | Reachable square classes | Positive gap | Negative gap |
| --- | ---: | ---: | ---: |
| T1 | 1 | 1 | 0 |
| M5 | 2 | 0 | 2 |
| M17 | 64 | 2 | 11 |
| F13 | 4 | 3 | 0 |
| F17 | 4 | 3 | 0 |
| R47 | 8 | 0 | 0 |
| P7, three rows | 4 | 4 | 0 |
| P7, four rows | 8 | 5 | 1 |
| P7, six rows | 32 | 7 | 2 |
| P31, three rows | 4 | 3 | 0 |
| P143, five rows | 16 | 6 | 0 |

These are counts of distinct ratios, not coefficient vectors. The
entire table's completeness is conditional on the finite Pell reduction
in [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]].
All displayed identities below can be checked without that premise.

## Finite reconstruction of the whole integer coset

Let $V$ be the full prime-valuation matrix. A weight-one product has
squarefree part of $PQ$ determined by $Vh$ modulo two, where $h$
ranges over binary vectors of odd weight. Enumerate those squarefree
integers $D$. The odd multiplier valuation ensures $D\ne1$.
The fundamental norm-one unit for each $D$ is constructed by its
continued-fraction period; balanced continuant multiplication avoids
repeated large norm tests. Its norm is checked exactly.

For every such $D$, use L7856's finite index reduction with the
preselected support $S$: an outside prime in the fundamental unit's
second coordinate excludes the class. Otherwise the retained local
valuation data supply $K$ and an explicit index bound $M$ with
$2^M>K(M+1)$. Recompute all Pell powers through $M$, test the local
valuation formulas, and retain integer neighbors. This is the exact
same conditional finite-index premise, not a new verification of it.

For each neighbor test both ratio orientations. Solve $Vh=v(P/Q)$
exactly over the rationals. All listed source matrices have full
column rank. Retain exactly the solutions with integral coordinates,
weight one and positive dyadic weight. Check the literal source
product and resulting ordinary signed unit equation. No coefficient
box limits this classification. The separately printed nonintegral
coordinate candidates do not classify arbitrary rational saturation.
L7857's accepted-product identity supplies the interpretation as rows.

For M17 this uses 64 square classes, 25 candidate neighbors, maximum
continued-fraction period 594 and maximum fundamental-unit coordinate
bit length 1039. All arithmetic is exact.

## Sign can change without changing support

M17 has inputs $(17,25,37,55,41,61,91)$ and exponents
$(1,1,1,2,1,1,4)$. With $\rho_i=(3n_i-1)/(3n_i)$,

\[
 \prod\rho_i^{(0,-1,-1,1,1,1,0)_i}=364/363,
 \qquad
 \prod\rho_i^{(0,-1,-1,1,2,0,0)_i}=14884/14883.
\]

These are positive rows $121\to91$ and $4961\to3721$, both with
exponent two, generated from a negative cycle. Their subsequent
positive rows are $91\to137$ and $3721\to2791$, with new primes
$137$ and $2791$. Conversely the first four positive rows from seven
with coefficients $(-1,0,1,1)$ give $560/561$, the negative row
$3\cdot187-1=16\cdot35$.

Joint-sign triple closure on M17 grows from seven to eleven to thirteen
rows; source-sign closure stops at eleven. The four-row P7 closure
has six rows jointly and five when restricted to positive gaps; the
full six-row P7 closure has nine jointly and seven positive. Where
both were computed, these joint triple closures match the complete
conditional integer coset table. This is not universal: the seven-row
path from 2375 is joint-sign triple-closed but gains
$3\cdot3214483+1=2\cdot4821725$ under five factors. Both-sign
five- and seven-factor closure stop at eight on this specified source;
neither statement classifies all arities.

## Height can decrease below every source input

Take the twelve positive unit-3 inputs

    12317,4619,6929,5197,1949,731,1097,823,1235,1853,695,1043

with exponents $(3,1,2,3,3,1,2,1,1,3,1,1)$ and final successor
$1565$. The product $\rho_9\rho_{10}/\rho_0=1582/1581$ gives
$3\cdot527+1=2\cdot791$. Its input $527$ is below the smallest
source input $695$ and is new to the path. The source support is

    2,3,5,7,13,17,19,31,41,43,109,113,139,149,313,823,1097,1949,5197.

The next row $3\cdot791+1=2\cdot1187$ introduces $1187$.
The finite search over all 6666 odd starts prime to three from five
through 20000, with up to twelve distinct row inputs, tests 4993274
index triples. It has 5879 accepted occurrences, 3583 negative and
2296 new positive relative to the selected parents. Four occurrences
have a new input below every source input. Occurrences are not
counts of distinct generated pairs.

These witnesses disprove sign preservation and monotone-height
restrictions at their stated scope. They do not form new periodic
orbits, establish source-forced growth, or preserve all successors.
