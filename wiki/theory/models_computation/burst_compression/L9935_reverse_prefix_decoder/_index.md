---
name: theory/models_computation/burst_compression/L9935_reverse_prefix_decoder
title: "Exact reverse decoding of a three-integral prefix"
desc: "A fixed rational tail admits at most two binary prefixes making the finite quotient integral at three."
tags: []
sources: []
id: L9935
statement: |
  Put q=8/9 and z=128/243. For any l>=1, rational R, and binary prefix
  epsilon_0,...,epsilon_(l-1), define C_j=sum_{i<j}epsilon_i,
  S_j=sum_{i=0}^j q^(i(i-1)/2+C_i)z^i and T_j=S_j/q^C_j.
  At most two prefixes have v3(q^C_l(T_l+R))>=0; if there are two,
  they differ only at epsilon_0. They are exactly the outputs of this decoder:
  start G_l=-R. For j=l,...,2 put u_j=q^(j(j-1)/2)z^j and H_j=j^2+4j.
  Reject unless v3(G_j-u_j)=-H_(j-1)+2e for some e in {0,1};
  that e is uniquely determined, and set epsilon_(j-1)=e,
  G_(j-1)=q^e(G_j-u_j). Finally retain each epsilon_0=e for which
  v3(q^e(G_1-z)-1)>=0. Zero has infinite valuation.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:03:04Z
updated: 2026-10-28T05:06:14Z
---

# Exact reverse decoding of a three-integral prefix

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9935_reverse_prefix_decoder/_proof|_proof]]: A fixed rational tail admits at most two binary prefixes making the finite quotient integral at three.

***

**Statement.** Put $q=8/9$ and $z=128/243$. Fix $l\ge1$ and
$R\in\mathbb Q$. For each binary prefix $\epsilon_0,\ldots,\epsilon_{l-1}$,
define $C_j=\sum_{i<j}\epsilon_i$,
$S_j=\sum_{i=0}^j q^{\binom i2+C_i}z^i$ and $T_j=S_j/q^{C_j}$.
At most two prefixes satisfy

$$v_3\bigl(q^{C_l}(T_l+R)\bigr)\ge0.$$

If two do, they differ only at $\epsilon_0$. They are exactly the outputs
of the following decoder, with $v_3(0)=\infty$.

Start at $G_l=-R$. For $j=l,l-1,\ldots,2$, put
$u_j=q^{\binom j2}z^j$, $H_j=j^2+4j$, and reject unless

$$v_3(G_j-u_j)=-H_{j-1}+2e\quad\text{for some }e\in\{0,1\}.$$

This $e$ is unique; set $\epsilon_{j-1}=e$ and
$G_{j-1}=q^e(G_j-u_j)$. Finally retain each first bit $\epsilon_0=e$
for which $v_3(q^e(G_1-z)-1)\ge0$.

**Current verification record.** Author-recorded, tier 0. No independent mathematical review or formal verification is claimed.

The [proof](_proof.md) establishes both necessity and sufficiency.
For a rectangular form with $l=M-d$ and $Q(z)\ne0$, the rational
$R=(P(z)/Q(z)-S_l)/q^{C_l}$ depends only on the fixed local word and
the fixed vector. This identifies the decoder's use without changing the
original prefix.

**How to verify.** Read the finite recurrence proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/_index|exact prefix checker]].
It cross-checks the decoder against all 4096 prefixes at order two and
retains compatible, expensive failing vectors for one Thue--Morse word.

## Roadmap

The decoder is complete. Prefix sparsity alone does not exclude a fixed
integer source; a coefficient-cost estimate is still required in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/limits|selection limits]].
