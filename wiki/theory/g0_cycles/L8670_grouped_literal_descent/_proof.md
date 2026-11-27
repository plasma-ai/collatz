---
name: theory/g0_cycles/L8670_grouped_literal_descent/_proof
desc: Summing the original matched rows gives positive exponents and a denominator intersection that forces integer weighted averages.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8670_grouped_literal_descent/_proof

At phase $j$, all indices with $r_i=r=je\bmod k$ satisfy
$i\equiv j\pmod k$. The cyclic successor bijects this group with the
group at $r'=(j+1)e\bmod k$. Put
$b^0_j=\lfloor(j+1)e/k\rfloor-\lfloor je/k\rfloor$.
The definitions, including the cyclic wrap $S_K=E$, give
$h_{i+1}-h_i=b^0_j-e_i$, hence
$w_{i+1}=2^{e_i-b^0_j}w_i$.

Multiply each original row by $w_i$ and sum over the group:

$$
mL_r+cF_r=\sum_{r_i=r}2^{e_i}w_ix_{i+1}=2^{b^0_j}L_{r'}.
$$

Dividing by $F_r=A2^{v_r}$ gives the claimed literal row. Summing the
exponents telescopes to $e$. Since each $e_i\ge1$,
$F_{r'}=\sum_{r_i=r}2^{e_i-b^0_j}w_i\ge2^{1-b^0_j}F_r$,
so $b_j\ge1$. Positive weights make each $y_j$ a weighted average,
with the stated minimum and maximum bounds.

The original $x_i$ are integers. Thus $L_r$ is dyadic and the odd part
of the denominator of $y_j=L_r/(A2^{v_r})$ divides $A$. Composing the
new closed rows, or any rotation, shows that the full denominator of
$y_j$ divides the odd number $2^e-m^k$. If these two odd integers are
coprime, $y_j$ has no denominator at all. The literal row then implies
$my_j+c$ is even, so $y_j$ is odd. Positivity already followed from
the average. Deterministic successor iteration gives a periodic orbit
whose least odd period divides $k$.

For $m=3,c=1$, a hypothetical nontrivial cycle with least possible odd
period has minimum at least five. The constructed cycle has minimum at
least as large and period at most $k<K$, a contradiction. This final
minimality argument does not assert that every cycle in every changed
map is impossible; the native multiplier and forcing are retained.
