---
name: theory/g0_cycles/L13044_unit_forcing_split_period/_proof
desc: "Strict integer order of the partial split map proves period collapse."
tags: []
sources: []
created: 2026-10-29T23:55:00Z
updated: 2026-10-29T23:54:08Z
---

# theory/g0_cycles/L13044_unit_forcing_split_period/_proof

***

Reduction modulo two in the split row gives $H_i=u_i\bmod2$. Thus each
row is the partial integer map

$$F_e(u)=\frac{3u+(u\bmod2)}{2^e},$$

defined when the numerator is divisible by $2^e$. On the source interval
it maps into the next source interval: its numerator is nonnegative and
at most $3x_i+1$. For two integers $u<v$ in its domain, the numerator
difference is at least $3(v-u)-1>0$. Therefore every row, and their
full-word composition $P$, is strictly increasing on its integer domain.

A strictly increasing partial map has no periodic orbit of length greater
than one. Indeed $P(u)>u$ implies $P^2(u)>P(u)$ whenever the second
iterate is defined, and induction prevents a return. The case $P(u)<u$
is identical with reversed inequalities. Since $P^n(u_0)=u_0$, we have
$P(u_0)=u_0$. Determinism of the row maps gives $u_{i+K}=u_i$, and parity
then gives $H_{i+K}=H_i$. Any conditions imposed on the resulting binary
height word, including $e_i+H_{i+1}-H_i\ge1$ and a specified minimum
phase having height one, are consequently already one-period conditions.

The unit forcing is a real hypothesis. At fixed forcing seven, the source
$x=7$ has exponent word $(2)$. Its split map is
$(3u+7(u\bmod2))/4$, and $3\mapsto4\mapsto3$. Over two periods,
$H=(1,0)$ gives the actual forcing-seven target $5\mapsto11\mapsto5$
with exponents $(1,3)$. This example uses fixed forcing seven; normalizing
the one-state source would change that forcing.

For the signed unit controls $3x-1$, the numerator difference is still
positive; for $5x+1$ it is at least $5(v-u)-1$. Their return maps likewise
have only fixed split points. This does not exclude their cycles: the
$3x-1$ cycle through five has proper fixed splits two and three. The
argument controls periods of auxiliary splits, not the existence of the
original cycles.
