---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/finite_tests
desc: "Exact source words preserve strict original bounded witnesses, close canonical gaps and the finite content tests."
tags: []
sources: []
created: 2026-10-27T16:52:22Z
updated: 2026-10-27T16:52:22Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/finite_tests

All statements here concern the declared finite inputs. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence/_index|executable replay]]
reads their full exponent words and recomputes literal states, coefficients,
gcds, zero values and norms. Floating values below are descriptive; strict
comparisons use integers. No finite scan supplies the uniform barrier.

## Original-family legality

Triangle labels are ordered by actual annular values. A pair correction
has equal-height endpoints, one among the triangle's three presentation
labels, including a zero coefficient. Multipliers are nonzero coprime
|p|,|q|<=3, and the actual combined coefficient gcd is removed. A pair
chosen independently of the triangle does not test this family. Such
unattached samples are not evidence for any count below.

## Period 15601

The thirty retained words have K=15601,E=24727,3679 climb blocks,
442 descent blocks and closing exponent one. Exact same-height pair
scans leave precisely words 5,6,7,22,23,29,30 without a strict pair.
All thirty nevertheless have a strict original bounded member. A strict
same-height pair embeds using a degenerate canonical triangle and the
same attached pair with p=q=1, followed by actual gcd two. The other
seven words have explicit legal presentations in the witness asset.

The complete canonical triangle scans below floor height forty are:

| Word | Labels | Triangles | Strict values |
|---:|---:|---:|---:|
| 5 | 268 | 3172316 | 0 |
| 6 | 263 | 2997411 | 2 |
| 7 | 265 | 3066580 | 2 |
| 22 | 268 | 3172316 | 2 |
| 23 | 266 | 3101560 | 4 |
| 29 | 272 | 3317040 | 8 |
| 30 | 264 | 3031864 | 5 |

There are no zero values in these seven triangle domains. Word five still
has the original bounded vector 4e119+e102-3e118-2e120: triangle
(119,102,118), attached pair (120,119), p=-2,q=1, actual gcd one.
Its active heights are 28,26,27,28, with v2=27,v3=1 and norm about
2^-0.711. Canonical-only survival therefore does not imply bounded survival.
On the same word triangles (0,17,15599) and (0,18,37) have distinct
norms about 0.217 apart.

## Period 190537 and the even-period closing test

The two retained large words have K=190537,E=301994,44936 climb blocks,
5396 descent blocks and closing exponent two. Both have minimum floor
height 25 and maximum 15298. The first has 165 labels below forty and
946 same-height pairs there; the fifth has 166 and 953. Every such pair
is nonstrict. Each declared 200000-member legal bounded sample has no
strict member, with 194 and 195 zeros respectively. These samples are
not complete bounded-family scans.

Both words have exact canonical norm gaps below two: on the first,
(1,20,28) versus (7,38,51), about 0.49289559; on the fifth,
(9,15,32) versus (10,12,28), about 1.18090368. The retained search is
only a witness finder; keeping one entry per norm bucket does not certify
absence of gaps when none is found.

At K=306,E=485 the even-period closing rule yields 72 climb blocks,
eight descent blocks and closing rows (1,4). The retained word is proper,
with all 306 rows and closure checked and floor heights 11 through 38.

## Local and uniform-lemma tests

Directed 256-bit logarithm intervals certify delta_K-Lambda>2^-15 at
K=15601 and >2^-18 at K=190537. These are finite constants, not the
large universal constants in the logarithmic-form argument.

On the first period-15601 word, the 24000 structural canonical/bounded
presentations comprise 23935 wide and 65 narrow cases. All wide cases
pass the coefficient-scaled real margin and whole-partition content
checks. A separate regional sample gives 168 two-region collapses,
including 107 opposite-sign homogeneous comparisons certified nonzero
by the three-adic valuation. Every tested peak transfer obeys
b<=512(1+R), with largest observed ratio about 17.94531. The narrow
stress sample checks 13977 cases where the minority-region triangle
coefficient is a three-adic unit and confirms v3(Z)=0 in each.

The finite tail grid enumerates 2048 words and five fixed endpoint
vectors, giving 10240 evaluations, 76 nonzero-form internal contexts and
512 formal-zero evaluations. All conditional unit-selected tail bounds
pass, including six two-adic and 128 three-adic tail events. The response
test checks 384 exact identities on 32 short words. These finite checks
test the lemmas' stated hypotheses; they prove no asymptotic cutoff.

The largest-gap and arbitrary-factor-four failures are retained in
[[theory/g0_cycles/L2318_largest_gap_coefficient_bound/_index|L2318]].
The integer control orbits are 5,7 and 17,25,37,55,41,61,91 for 3x-1,
and 13,33,83 and 17,43,27 for 5x+1. They remain literal cycles.
