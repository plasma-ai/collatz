---
name: research/g0_cycles/coupled_height_excursions/unit_laboratories
desc: "Exact finite comparison-map searches find no primitive even-even unit source in their stated domains, without a general exclusion inference."
tags: []
sources: []
created: 2026-10-26T16:18:37Z
updated: 2026-10-26T16:18:37Z
---

# research/g0_cycles/coupled_height_excursions/unit_laboratories

[[research/g0_cycles/coupled_height_excursions/_index|..]]

[[research/g0_cycles/coupled_height_excursions/unit_laboratories/evidence/_index|evidence/]]: Rerun the complete finite multiplier and Gaussian unit-forcing laboratories with exact arithmetic and no skipped cells.

***

The [half-cell selector](../half_cell_occupancy.md) needs an ordinary
unit-forcing source. The forcing-covariant controls keep ordinary differences
but lose ordinary unit sums. These two finite laboratories test whether a
different multiplier or a different ring supplies a small ordinary
unit-forcing comparison source. Both searches are exact on their stated
domains. Their emptiness supplies no all-period exclusion and no obstruction
to using ordinary sum closure in the original selector.

## Positive odd multipliers

Let q be odd and let T_q(x)=(qx+1)/2^{v_2(qx+1)} on positive odd integers.
The search covers every odd q from 5 through 1023, every even presentation
length K from 2 through 300, and every even exponent total A satisfying

$$q^K<2^A\le(q+1)^K.$$

These are necessary bounds for a positive cycle in this finite length range:
the product identity is

$$2^A=\prod_{i=0}^{K-1}\left(q+\frac1{x_i}\right).$$

For each cell, let B be the least positive integer satisfying

$$(qB+1)^K<2^A B^K.$$

It exists since 2^A>q^K. A hypothetical cycle has minimum below B. Every
positive odd start below B is therefore iterated for K steps. A start may
be discarded once its accumulated exponent exceeds A, or once it reaches
a smaller value before the final step; some rotation of every cycle still
starts at its minimum and is not lost by this pruning. All arithmetic is
integer arithmetic, with no floating-point approximation or cap on B.

There are 44831 cells, 349190 tested odd starts, and largest B=221336.
None contains a source
whose least odd period is its even presentation length. The encountered
cycles reduce to these thirteen primitive classes, with each word based at
its minimum:

| q | Minimum | Primitive exponent word |
|---|---|---|
| 5 | 1 | (1,4) |
| 5 | 13 | (1,1,5) |
| 5 | 17 | (1,3,3) |
| 7 | 1 | (3) |
| 15 | 1 | (4) |
| 31 | 1 | (5) |
| 63 | 1 | (6) |
| 127 | 1 | (7) |
| 181 | 27 | (3,12) |
| 181 | 35 | (6,9) |
| 255 | 1 | (8) |
| 511 | 1 | (9) |
| 1023 | 1 | (10) |

Each has odd primitive period or odd primitive exponent total. Repeating
one makes an even-even presentation, but does not supply a primitive
even-even source. The table describes cycles encountered in the declared
cells; it is not a census of all cycles for these multipliers.

The primitive exponent period equals the orbit period. Indeed, if a word
is a repetition of a block, the affine map of that block has slope
q^p/2^b, which is positive and unequal to one. A fixed point of a positive
iterate of that map is already its fixed point. The retained check also
replays each reduced primitive class directly.

## Gaussian integer comparison

Let pi=1+i and consider x mapped to (3x+1)/pi^{v_pi(3x+1)} on Gaussian
integers not divisible by pi. No positivity order is imposed. For a
positive word w=(e_0,...,e_{K-1}) of total A, put

$$\rho(w)=\sum_{j=0}^{K-1}3^{K-1-j}\pi^{e_0+\cdots+e_{j-1}}.$$

The only possible initial value is rho(w)/(pi^A-3^K). The program tests
Gaussian divisibility for every ordered positive composition with
K in {2,4,6} and even K<=A<=4K. These 21 cells contain 77766 ordered
words, none with an integral fixed point. In particular, no primitive
even-even Gaussian cycle occurs in this finite domain.

This domain contains every even-A cycle at those three periods. In a
nonzero Gaussian integer cycle, |x_i|>=1 and

$$2\le\left|3+\frac1{x_i}\right|\le4.$$

Multiplication yields 2K<=A<=4K, which lies inside the tested range.
The conductor and numerator are both units modulo pi. An integral initial
value has integral intermediate states: their denominators divide both a
power of pi and the pi-coprime conductor. Every rotated numerator is also a
unit, so all states are pi-units and the displayed exponents are exact.
The program checks these properties directly whenever it finds an integral
presentation. Thus positive-word enumeration has not substituted rational
or incorrectly valued paths for the specified Gaussian dynamics.

## Consequence for the selector

The [entry point](evidence/_index.md) reruns both complete finite checks.
Their only negative conclusion is the absence of a comparison source in
the declared cells. Neither an ordinary source at a larger period nor a
different ring is excluded. In particular, these results do not show that
the constructive half-cell route is unrepairable, and do not replace its
open ordinary-source implication. The forcing-125 and forcing-251
counterexamples remain the available exact tests of the covariant repair;
they fail the original unit-sum hypothesis explicitly.
