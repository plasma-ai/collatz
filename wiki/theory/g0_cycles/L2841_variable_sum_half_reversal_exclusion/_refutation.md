---
name: theory/g0_cycles/L2841_variable_sum_half_reversal_exclusion/_refutation
desc: "Halving a positive integer sum cycle with forcing one plus a height power can reverse its normalized difference."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# theory/g0_cycles/L2841_variable_sum_half_reversal_exclusion/_refutation

[[theory/g0_cycles/L2841_variable_sum_half_reversal_exclusion/_index|..]]

***

Take $t=3,a=5$ and

$$
S=(93,18,28,43,73,59,93),\quad
\alpha=(4,1,1,1,2,1),\quad H=(3,0,0,4,4,3).
$$

The six equations have forcing
$(9,2,2,17,17,9)=1+2^H$ and hold exactly in positive integers.
The complementary exponents
$\alpha_i+H_{i+1}-H_i=(1,1,5,1,1,1)$ are positive.
All six initial values are distinct and $\sum\alpha=10$.
Halving gives $h=1$, starts $(93,43)$ and exchanged endpoints
$(43,93)$. Thus the normalized sum closes, while the differences
are $7$ and $-7$. This proves the refutation.

This is the unit-normalized sum of a rotation of the forcing-1753
source used in
[[theory/g0_cycles/L2833_least_cycle_jacobi_selector/_index|L2833's control]].
Its original unit-normalized difference is nonordinary. The witness
therefore refutes the scalar variable-forcing induction, not the
same-source unit reconstruction implication. Retaining the original
full $M$ condition could evade it, but no recursive exclusion for
that enriched state is proved here.
