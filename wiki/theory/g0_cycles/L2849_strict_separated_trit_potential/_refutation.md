---
name: theory/g0_cycles/L2849_strict_separated_trit_potential/_refutation
desc: "A unit equality rectangle prevents every separated positional trit potential from being strictly monotone on all filtered sum-closed pairs."
tags: []
sources: []
created: 2026-10-27T18:18:52Z
updated: 2026-10-27T18:18:52Z
---

# theory/g0_cycles/L2849_strict_separated_trit_potential/_refutation

***

[[theory/g0_cycles/L2848_balanced_unit_gap_contraction/_index|The explicit pair used to refute L2848 satisfies all the required path filters]].
At $(t,a)=(17,27)$ it is $445,581\to433,593$. The trits of
$(z-1)/2$, least significant first and padded to six places, are

| $z$ | $(z-1)/2$ | trits |
| ---: | ---: | --- |
| 445 | 222 | $(0,2,0,2,2,0)$ |
| 581 | 290 | $(2,0,2,1,0,1)$ |
| 433 | 216 | $(0,0,0,2,2,0)$ |
| 593 | 296 | $(2,2,2,1,0,1)$ |

All higher digits are zero. At each position the unordered input pair
of trits equals the unordered output pair; only position one exchanges
its two trits. Hence for *any* functions $f_j$,

$$F(445)+F(581)=F(433)+F(593).$$

This contradicts the proposed strict inequality, in either direction.
It also covers any finite number of positions, or infinite separated
sums with $f_j(0)=0$. The ternary addition carries agree as well:
$(0,0,0,1,1)$ after deleting trailing zeros.

The obstruction concerns functions separated by digit position on
these local pairs. It does not exclude word-dependent functions,
interactions between digits, or weights using a closed cyclic seam.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/failed_repairs|interaction and trit-swap tests]]
state the exact failures of three specific correlated repairs and one
candidate involution; they make no claim about all such constructions.
