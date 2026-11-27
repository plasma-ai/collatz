---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/finite_sections
title: "Exact finite sections and repairs"
desc: "Complete prefixes and integral rows retain native prices, exact character ideals and long-jet counterexamples without asserting useful minima."
tags: []
sources: []
created: 2026-10-29T22:16:24Z
updated: 2026-10-29T22:16:24Z
---

# Exact finite sections and repairs

***

[[theory/models_computation/burst_compression/L12733_finite_terminal_sections_and_repairs/_index|The finite proposition]] is checked by
[the evidence entry point](evidence/_index.md). The domain is the 66
integral polynomial row files and six general-descent files under
`evidence/assets/`, together with the formula-generated domains below.
Every row file records all coordinates and the entire prefix. Local masks
put their bits least significant first at indices 6n+1,...,9n-1 and
put zero elsewhere. TM is the binary digit-parity word. The expensive
order-ten local word is `11000001000111111111111110011`, with zero
outside its local window; its complete prefix has 92 bits. Each random
fixture is specified by its complete retained prefix. Different orders
are separate formal fixtures; comparisons asserting an unchanged prefix
use identical bits. None supplies an ordinary source.

## Residual and character sections

These are actual coefficient heights and exact native prices of retained
rows, not lower bounds on minima. Reduction used all residual equations
before lifting; every complete row is replayed independently of that
search. Native price is the certified input precision minus the bit
length of the larger complete integer original. This is conservative
when the actual tail has positive cancellation excess.

| Row | n | t | H | native three | native five |
|---|---:|---:|---:|---:|---:|
| residual TM | 8 | 8 | 261 | 1036 | -2321 |
| residual TM | 10 | 10 | 2236 | 1571 | -3601 |
| residual expensive | 10 | 10 | 3688 | 1569 | -3560 |
| residual fixed random | 12 | 12 | 39871 | 2212 | -5155 |
| character TM | 8 | 8 | 680 | 1036 | -2323 |
| character expensive | 10 | 10 | 6744 | 1566 | -3564 |

Every price is recomputed from its retained witness. All native-five
values include every 25^D and remaining 5^E factor.

| Mask, n=4 | t | complete character ideal | retained section H | native three |
|---|---:|---|---:|---:|
| 96 | 0 | 2Z | 9 | 305 |
| 96 | 4 | Z | 84 | 295 |
| 752 | 0 | 16Z | 326 | 304 |
| 752 | 4 | Z | 287 | 296 |

The first-cutoff dimensions are five and one respectively. The 16Z
section is nevertheless certified by the direct tail test with excess
zero; the sufficient condition v2(chi)<=2 is not necessary. The
expensive order-ten first-cutoff lattice has dimension one. Its
character generator has valuation one, but the retained section has
430-bit H and native prices 1179 and -3934. Its parity does not pay
its integral lift. Larger cutoff t=10 gives the small section above.

## Exact failure of the long-jet cutoff

Prescribe the free-column-zero formal solution through normalized degree
K=2n, up to a scalar c. At n=4,t=12 the complete integral scalar ideals
over all 2048 masks are six zero ideals, five ideals 3Z and 2037 ideals Z.
The checker reconstructs every complete lattice and homogeneous jet
constraint. The following cells give exact same-word repairs:

| mask | cutoff | scalar ideal |
|---|---:|---|
| 1 | 12 | zero |
| 1 | 13 | Z |
| 1025 | 12 | zero |
| 1025 | 13 | Z |
| 1024 | 13 | zero |
| 1024 | 14 | Z |
| 1171 | 12 | 3Z |
| 1171 | 13 | Z |

Thus t=3n is false for this long prescribed jet. It is not false for
all useful rows merely because that particular section is absent.
The mask1171 rows have c=3,H=152 at t=12 and c=1,H=44 at t=13.
The odd scalar three causes no two-adic cancellation obstruction.

Further exact full-jet sections are retained for TM n=4,6,8 at
(t,H)=(12,17),(18,195),(24,2573), fixed random n=6 at (18,130),
and expensive n=10 at (30,5722). All have c=1, zero tail excess,
positive native-three prices and negative native-five prices.
Adaptive shorter jets include mask1 at K=0,t=5,H=10 and mask1024
at K=0,t=6,H=30, and near-terminal one-jet sections include
TM n=6,t=6,H=46; TM n=8,t=8,H=521; and expensive n=10,t=10,H=8933.
The retained rows certify existence and prices. No unretained search
boundary is asserted to be minimal.

## Same-prefix cofactor failure and repair

The near-terminal circuit uses columns 2,4,...,2n and 2n-1.
The following primitive polynomial rows have chi=+/-1 and zero tail
cancellation excess:

| n | t | H | native three | full primitive three | native five |
|---|---:|---:|---:|---:|---:|
| 8 | 144 | 4050358 | 636 | 636 | -2715 |
| 12 | 544 | 1112433258838 | 566 | 566 | -7278 |
| 16 | 1322 | 57980276145667912968 | -249 | -242 | -14720 |

At n=16, on exactly the same prefix, the adjacent-column circuit
0,...,16 has t=663,H=11415890019303394 and full primitive surplus
2633. Its chi is zero and its cancellation excess is three, which still
satisfies the direct certificate. The even-column circuit 0,2,...,32
has t=1351,H=42459358680463906113 and primitive surplus -350.
The checker verifies prefix equality, every polynomial equation and
complete integer gcd normalization in these comparisons.

These negative numbers certify the cost of specified directions; they
are not negative minima for the full lattice. The paid adjacent repair
prevents treating the first failed circuit as a structural obstruction
to flexible degree and height.

## Formula controls and exhaustive local checks

The code constructs both Gaussian edge rows for n=2,4,8,16. Each has
zero cancellation excess and H<=2^n. At n=16 the left/right native-three
prices are 4273/4239 and the native-five prices are -5670/-5536.
The left character vanishes and its unit is one tail order higher.

The mixed zero-original formulas are reconstructed at n=35,40 with
zero cutoff, complete windows and nonzero point evaluation. Their
complete original pairs are exactly zero; neither a native height bound
nor symbolic nonvanishing is treated as a useful integer. The six
nonconstant symbolic-descent fixtures use structured, TM and fixed
random prefixes at n=4,6, and verify every extra row, integral quotient,
height bound and complete zero-original pair.

Finally, every local word at n=2,3,4 is checked on an independently
constructed full integral formal first-jet basis. The respective vector
counts are 192, 2048 and 20480, totaling 22720. These finite checks
support the exposed general proof of the character identity; they do
not replace it or prove a uniformly paid section.
