---
name: research/g0_cycles/nonaffine_words/source_selection/limits
desc: "Actual occupancy, strip scope and Fourier examples prevent unsupported method-wide conclusions."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_selection/limits

***

For q=3^p define cell(S)=(S mod q,floor(S/(qD))). All phase
combinations lie in gZ, with d=D/g. Each block of length qD contains
qd multiples of g and has q residue cells. At ordinary admission d=1,
writing S=Dn shows that the cell determines n exactly: its residue
determines n modulo q and its quotient determines floor(n/q). Odd and
even coefficient sums therefore occupy disjoint cells.

This necessary capacity is not a prohibition on counting proofs. A
structural lower bound forcing excessive occupancy could contradict it
and prove d>1. No such source-derived bound is proved here. Formal tuple
counts do not count distinct occupied cells, and same-parity collisions
do not supply the required cross-parity collision.

## Actual support tests

Four retained binary words have rational centered-clock widths at most
5/2,4,8,8, where the rational height is (K P_i-Ai)/K. They all have
(K,A)=(15601,24727), gcd(D,C_0)=1 and no equal half. Their normalized
minimum floors are 128900010,84139458,32891954,32826320. Among the
same 64 lowest phases, the pair and triple real-sum ranges are disjoint;
the five-term cell test has zero intersections at p=0,1,3,8,12.

Instead take triples from those 64 phases and pairs from 256 actual
phases centered at 3/2 of the triple-pool median. Exact counts of triple
tuples meeting an occupied pair cell are:

| Rational width / input | p=0 | p=3 | p=8 |
| --- | ---: | ---: | ---: |
| at most 5/2 | 209 | 514 | 475 |
| at most 4 | 93 | 326 | 307 |
| at most 8 | 50 | 120 | 175 |
| edited width at most 8 | 56 | 110 | 177 |

These are tuple counts, not counts of distinct numerical combinations.
The edited input has a five-unit-term witness with positive phases
(2207,7816,12340), negative phases (7829,2217), v3=9 and
core/D approximately 0.0089429064. All four also have retained unit,
(1,2,-2) and (1,2,-4) witnesses. One wide input has K distinct
length-28 factors and a pair witness at (5071,3811), valuations
(v2,v3)=(35,6). Distinctness at one sufficient window length is not
the reach of every exact phase-difference test.

Joint edits against weighted and adaptive witnesses do not eliminate
them. The retained final joint word has minimum floor 445256 and g=5;
unit and weighted witnesses reappear, and adaptive cells still intersect.
On the original small-weight word at p=0, the low pools occupy 2078
pair cells and 45455 triple cells in a containing universe of 12582949
cells. The adaptive counts are 32880 and 45455 in 126372899 cells.
Their intersections are real, but the crude sufficient inequality
|A|+|B|>|U| does not hold. The missing input is quantitative source
structure, not an assumption of generic mixing.

## Window and strip scope

The [[theory/g0_cycles/L11688_seam_paid_window_separation/_index|window test]] pays Omega=Delta+Lambda/log 2, since cyclic factors see the endpoint
seam. Few defects with unrestricted clock sizes need not have small
discrepancy or factor complexity. An actual factor count or proved
complexity theorem is required.

At (K,A)=(15601,24727), Omega<2 gives an ordinary maximum below
3^20/2. Thus its length-20 factors would be distinct. Exact raw-strip
counts at widths 1.1,1.5,1.7,1.8,1.9,1.94 are respectively
94,23552,140544,279936,613008,1096416. This test excludes width
below 1.1 at that count pair, but not the other listed widths. The
[[theory/g0_cycles/L11689_conditional_narrow_strip_tail/_index|conditional uniform tail]] has its own explicit hypothesis and huge threshold. A rate comparison
near 1.94 without an effective continued-fraction bound does not justify
discarding every narrower source or declaring the wider remainder the
whole open target.

## Fourier scope

Failed absolute character-sum estimates on a few count classes do not
establish a universal zero-count barrier. In Z/65 take
S={1+5j:0<=j<13}. Its Fourier sums vanish except at the five
frequencies divisible by 13, where their magnitudes are 13. The mean
plus nonzero-frequency absolute error is

    13/65+4*13/65=1<13.

The set is a single 13-cycle under adding five and omits zero. If a
separate argument gives a zero count in 13Z, this absolute bound forces
zero; the translation action alone does not imply that divisibility.
This is not a Collatz word; it refutes only a general inference from
sparsity and rotation counting. At fixed (K,A), imprimitive words also
need attention: an admitted count is not automatically divisible by K
unless the counted rotation orbits all have that size.

These limitations leave the [[research/g0_cycles/nonaffine_words/source_selection/_index|source-forced strictness and descent links]] open. They do not classify all possible suppliers or prove a barrier
to every algebraic or counting repair.
