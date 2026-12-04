---
name: theory/g0_cycles/L2850_zero_quotient_target_transfer/_refutation
desc: "Zero canonical arrays, pinned endpoint bounds and either one full normalized conductor do not force a half target at changed forcing."
tags: []
sources: []
created: 2026-10-27T18:18:52Z
updated: 2026-10-27T18:18:52Z
---

# theory/g0_cycles/L2850_zero_quotient_target_transfer/_refutation

***

Take $d=67,t=8,a=15$. The primitive cycle values are

```
17,59,61,125,221,365,581,905,1391,265,431,85,161,275,223,23
```

and the word is

```
1,2,1,1,1,1,1,1,4,1,4,1,1,2,5,3
```

Each adjacent relation is exactly $3x_i+67=2^{w_i}x_{i+1}$,
cyclically. Here $D=26207$, $M=39329=67\cdot587$; thus the normalized
unit rational cycle retains the whole $D$ but not the whole $M$.
All full canonical residues equal the values, all oriented half
quotients vanish, the canonical endpoints lie in $(0,2\cdot3^8)$,
and the absolute half-height is nonconstant.

The exact minimum argument on the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/quotient_controls|control page]]
bounds every shorter cycle minimum by 2131. Exhausting those odd
minima proves coprime leastness; indeed the only shorter ordinary
cycle is the standard fixed point 67. The whole $(8,15,67)$ half
cell is empty. The retained evidence recomputes all these finite facts
from integer transitions rather than trusting stored census output.

The other conductor can survive instead: $d=191,t=12,a=23$ has
primitive minimum 47, full $M=8920049$, and $D=7857167$ divisible by
191. Its complete half cell is empty and it satisfies the same
canonical-array and leastness hypotheses. Its inputs and exact checks
are retained with the first control.

Neither control has zero inverse additions at all cuts. Those sums
are 101 and 350, respectively. Full carries, half quotients and
inverse additions are distinct arrays. In particular these examples
cannot refute a supplier using both full conductors and literal-unit
inverse data on one ordinary unit source. The refutation concerns
exactly the relaxed statement above.
