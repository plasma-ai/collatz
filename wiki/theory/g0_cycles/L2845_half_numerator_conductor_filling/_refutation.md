---
name: theory/g0_cycles/L2845_half_numerator_conductor_filling/_refutation
desc: "Even a midpoint in the same exact conductor residue class need not be a legal half-word numerator."
tags: []
sources: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T15:58:34Z
---

# theory/g0_cycles/L2845_half_numerator_conductor_filling/_refutation

***

Take $t=6$, $a=11$, $M=2777$ and

$$e=(2,1,3,2,1,2),\quad f=(6,1,1,1,1,1).$$

Their numerators are 2639 and 13747; their difference is $4M$,
and their midpoint is $8193=2639+2M$. Suppose this midpoint were
the numerator of a legal word. For length $n>1$, the first letter
is forced to be $v_2(N-3^{n-1})$, because the remaining numerator
after dividing by that power of two is odd. Starting from 8193
forces the prefix $(1,1,7)$. This has total nine and leaves only
two units for three positive letters, which is impossible.

Thus the midpoint is absent even though it is odd and occupies
the same residue class modulo $2M$. No ordinary-sum condition is
assumed in the refuted statement. The example therefore does not
refute a supplier that retains both conductors of one ordinary
unit source. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/failed_repairs|residue repairs]]
give further required controls and the exact missing source input.
