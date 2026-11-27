---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices
desc: "Full finite determinant and signed-pair prices, including positive exceptions, shifted odd content and ordinary/signed/quinary controls."
tags: []
sources: []
created: 2026-10-28T23:02:30Z
updated: 2026-10-28T23:02:30Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices

Use the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/source|complete literal source]] and the four families of [[theory/g1_tower/L11046_positive_paired_cancellation/_index|paired cancellation]].



For each family the first test uses the full determinant at a=1, clears each
entire rational row, and divides the gcd of ALL integer coefficients. Its
original degree is N for U and its state normalization, and 2N for Z,W.
The exact compatible-source valuation and entire coefficient one-norm are
then computed. H below is bit_length(norm), not an approximate logarithm.

| N | family | degree | V | H |
| --- | --- | --- | --- | --- |
| 2 | U | 2 | 491 | 471 |
| 2 | state | 2 | 529 | 501 |
| 2 | Z | 4 | 1314 | 1704 |
| 2 | W | 4 | 3702 | 4766 |
| 4 | U | 4 | 2796 | 2880 |
| 4 | state | 4 | 3032 | 3097 |
| 4 | Z | 8 | 6580 | 8215 |
| 4 | W | 8 | 21069 | 26518 |
| 6 | U | 6 | 8198 | 8801 |
| 6 | state | 6 | 8792 | 9407 |
| 6 | Z | 12 | 18358 | 22668 |
| 6 | W | 12 | 62338 | 78008 |
| 8 | U | 8 | 17977 | 19858 |
| 8 | state | 8 | 19086 | 21055 |
| 8 | Z | 16 | 39208 | 48190 |
| 8 | W | 16 | 137752 | 171966 |

The nonlinear repairs have negative gain at every tested order despite their
real root guard and genuine source cancellation. No content prime other than
two or three occurs in these sixteen complete gcds. These finite facts are
not an asymptotic loss theorem or a prohibition on other nonlinear operators.
The failure point is the full original height after (2), not nonvanishing or
missing shallow terms.

## A signed repair that actually recovers finite gain

Fix one tested order N and let P,Q be the two primitive U/state determinant
polynomials. They are linearly independent; their coefficient vectors have
positive entries in the retained inputs. Let u=P(xi), v=Q(xi),
e=min(v2(u),v2(v)). At precision K>e, after ordering u to have valuation e,
the COMPLETE coefficient lattice is

    Lambda_K = Z(2^(K-e),0)+Z(-rho,1),
    rho=(v/2^e)/(u/2^e) mod 2^(K-e).                  (3)

For every (a,b) in this lattice, aP+bQ has source precision at least K.
The implementation performs exact Gauss reduction in the two-dimensional
metric induced by the FULL output coefficient vectors. It then examines
coprime combinations of the reduced rows with coefficients in [-4,4].
This finite strip is not an optimization over every integer vector.
Every candidate is divided by its full coefficient gcd before its source
valuation, original norm and degree are compared. A Sturm sequence rejects
all candidates with a nonnegative real root. The retained best candidates
also have positive coefficients, an independent simple guard.

The signed repair succeeds at its finite price-repair task. A large finite
bound is not by itself progress on the universal cofinal supplier; even a
long compatible prefix can force a large finite seed. In particular:

| N | requested K | primitive V | norm bit length | gain interval from bits |
| --- | --- | --- | --- | --- |
| 2 | 2577 | 2576 | 1513 | [531.5,532) |
| 4 | 5080 | 5083 | 4119 | [241,241.25) |
| 6 | 10840 | 10838 | 10407 | [71.8333,72) |
| 8 | 27278 | 27279 | 25091 | [273.5,273.625) |

Lower primitive V than requested K is not a defect: the complete binary
content has been divided and explicitly paid. The computed decimal gains
are approximately 531.70059, 241.15894, 71.86783 and 273.57129, but the
certificates use integer valuations and full integer norms. All polynomials
refer to the SAME infinite formal original source. They give only finite
lower bounds on a hypothetical positive integer realizing this fixed word.


## Complete-head and finite-rank replacements

 complete rational rows, the entire polynomial
gcd and the actual literal source. At a=1, paired spacing gives:

| N | V | primitive norm bit length | C |
| --- | --- | --- | --- |
| 2 | 353 | 387 | 1 |
| 4 | 1224 | 1705 | 1 |
| 6 | 2568 | 4318 | 1 |
| 8 | 4397 | 8624 | 1 |
| 12 | 9481 | 23983 | 1 |
| 16 | 16524 | 51046 | 1 |

The unpaired order2 has valuation148 and norm bit length136,
so it gives a positive finite gain of about12.1384; the unpaired orders
4,6,8,12,16 lose. This finite exception supplies no cofinal estimate.
Four varying-start paired tests lose as well. In particular (N,a)=(2,2) has C=55: this is an
explicit check against extrapolating the a=1 content table to all starts.
The alternating-defect control has remaining odd content bit lengths
41,422,1597 at N=4,8,12, but its full gains still lose in these tests.
Periodic content is therefore not silently assumed absent, nor is it
assumed sufficient for this different determinant.


The finite-rank moment family uses the rational extension in
[[theory/g1_tower/L11051_finite_rank_moment_replacement/_index|L11051]].
Its ten inputs (N,r) are (2,1),(3,1),(3,2),(4,2),(4,3),
(6,2),(6,3),(6,5),(8,4),(8,7). Each retained polynomial has degree r,
positive coefficients and negative complete gain. This is a finite
statement, with no all-order root guard or loss theorem for this family.

Four varying-start paired inputs are (a,N)=(2,2),(3,4),(5,2),(8,4).
The alternating-defect controls have N=4,8,12. The complete input and
expected-price table is `evidence/assets/finite_cases.json`; all full
polynomials and source checks are regenerated by
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/_index|the evidence entry point]]. These comprise
16 native paired,13 signed and29 rank-reduction construction rows.

## Integrality and controls

An actual positive integer M would give the permanent source-root
direction Q(M)P(X)-P(M)Q(X). Exact tests at M=1,5,7,27 reject those
directions. The independent affine control Delta(X)=9(X-7)/4096
remains zero at7. Neither a formally nonzero polynomial nor a large
source-congruence index supplies the nonzero value condition.

Conjugating the shortcut3x+1 system by x->-x gives the3x-1 system.
For these complete-head polynomials D_minus(X)=(-1)^N D_plus(-X),
so the negative real root becomes positive: the root guard cannot be
carried across this control unchanged. Literal cycles are retained for
3x+1 at seed1 with word10,3x-1 at seed5 with word110, and5x+1 at
seed1 with word11000. No control cycle is identified with the infinite
Thue-Morse word, and no unconditional supplier is claimed for any map.
