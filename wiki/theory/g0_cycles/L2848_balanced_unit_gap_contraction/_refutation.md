---
name: theory/g0_cycles/L2848_balanced_unit_gap_contraction/_refutation
desc: "Strict gap contraction fails on filtered sum-closed ordinary unit paths even when the complete half cell is empty."
tags: []
sources: []
created: 2026-10-27T18:18:52Z
updated: 2026-10-27T18:18:52Z
---

# theory/g0_cycles/L2848_balanced_unit_gap_contraction/_refutation

***

Take $t=17,a=27$ and ordinary unit paths

$$(x,y)=(445,581),\qquad (X,Y)=(433,593).$$

Their words are

```
e = (3,1,1,2,1,2,1,1,1,1,1,3,1,1,1,4,2)
f = (4,3,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1)
```

Exact iteration checks both totals 27, all 34 distinct initial values
above one, word primitivity, and nonconstant absolute half-height
ranging from zero to five. Both initial values are prime to three.
The sum closes at 1026, while the gap increases from 136 to 160.
Both half quotients and every inverse addition are zero.

The [evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/_index.md)
reconstructs these paths and the entire half cell. Its exact product
bound puts the minimum of every cycle in the $(17,27)$ half cell at
most 146. Following each odd candidate minimum to its first return,
a smaller value, or 17 steps finds no compatible cycle. This also
checks imprimitive words by retaining any period dividing 17 with
the required repeated total. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/quotient_controls|minimum-bound argument]]
proves the enumeration complete without a size cutoff.

This is an open complementary pair: $\delta=y-X=148\ne0$.
It refutes the displayed local implication, not the ordinary closed-source
supplier or L2831's reversal exclusion. The opposite gap direction is
also attained by $695,1391\to719,1367$ at $(t,a)=(29,46)$, with the
same filters. A proof confined to exact closed sources remains open.
