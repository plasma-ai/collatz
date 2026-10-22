[cut]

L797(a) excludes, by the same proof, every source whose relation runs of
weight at most 127 have unbounded scores `7R - 2c i_T` (for larger weights it
needs `v_2(c_R) <= 6` explicitly). These are the witnesses of
bounded height and bounded support in the Padé language.

[cut]

> **Proposition BW [cut].** Fix
> `W >= 2`. For the uniform Bernoulli measure on `xi`, almost surely the
> scores `7R - 2c i_T` of all relation runs of weight at most `W` (nonzero
> integer weights `eps_t`, positions `i_1 < ... < i_T`, relation
> `sum_t eps_t a_(i_t+m) = 0` for `0 <= m < R`) are bounded above.

*Proof.* Fix positions and weights. Reveal `m = 0, 1, ...` in turn. The
letter `a_(i_T+m)` has the largest index in relation `m` and does not occur
in relations `m' < m`, so conditional on all earlier letters the relation
`m` holds for at most one of its two values, with probability at most
`1/2`. A run of length `R` therefore has probability at most `2^(-R)`. A
score at least `B` needs `R >= (2c i_T + B)/7`. There are at most
`(i_T + 1)^W (2W + 1)^W` position and weight choices with largest position
`i_T`, so the probability of some score at least `B` is at most
`sum_(n>=0) (n+1)^W (2W+1)^W 2^(-(2cn+B)/7)`, which is a finite constant
times `2^(-B/7)` and tends to 0. ∎

[cut]

Thus these unbounded-score criteria of each fixed weight, including `COL`,
`ANTI` and their multi-term relatives, cover null sets of sources. The
countable union over fixed weights is null too. This is a coverage theorem,
not a statement that a specified hypothetical realizer is outside them,
and not an obstruction to every instrument using bounded-weight data. A
realizer-specific theorem forcing one of these criteria would be additional
mathematics.

[cut]
