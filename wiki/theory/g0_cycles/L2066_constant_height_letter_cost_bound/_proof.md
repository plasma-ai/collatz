---
name: theory/g0_cycles/L2066_constant_height_letter_cost_bound/_proof
desc: "Proof of L2066: A positive cyclic mean with all phases at least one obeys an exact letter-cost and large-letter count bound."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/g0_cycles/L2066_constant_height_letter_cost_bound/_proof

***

The hypotheses imply $\sigma_i\ge1$ and, from the next phase,
$\sigma_i\ge(2^{e_i}-1)/3$. Therefore

$$3+1/\sigma_i\le
\begin{cases}4&e_i=1,2,\\3\,2^{e_i}/(2^{e_i}-1)&e_i\ge3.\end{cases}$$

Multiplying the cyclic equations cancels the $\sigma_i$ and gives
$2^a=\prod_i(3+1/\sigma_i)$. Dividing by the displayed upper bounds
proves $K\le1$.

For every letter, $\kappa(e)\ge2^{e-2}$. When $e\ge3$ its ratio to
$2^{e-2}$ is $\tfrac43(1-2^{-e})\ge7/6$. This proves the lower bound.
The exact integer inequality $7^5>2\,6^5$, with $b_3>0$, gives

$$K^5>2^{5(a-2t)+b_3}.$$

As $K\le1$, the exponent on the right must be negative, giving the strict
count bound. No integrality is used. An ordinary forcing-one coupled
source supplies the hypotheses with $\sigma=(X+BY)/(B+1)\ge1$, but a
rational companion with the same lower bound also satisfies them.


**Verification record.** Author-recorded argument and exact author checks; no independent review.
