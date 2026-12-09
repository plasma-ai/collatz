---
name: theory/g2_divergence/L4684_complete_parity_bank_mean/_proof
title: Exact mean bound for complete parity banks proof
desc: All parity words give explicit first moments, which bound a finite odd-step progression without selecting a persistent original.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-12-09T08:21:53Z
---

# Exact mean bound for complete parity banks proof

***

The shifted branch maps are $z\mapsto3z/2$ at an odd input and
$z\mapsto(z+1)/2$ at an even input. Starting with $E_\varnothing=0$,
an extension at time $h$ obeys

$$
E_{w\epsilon}=3^\epsilon E_w+(1-\epsilon)2^h.
$$

Summing $3^{O(w)}$ over all words gives $(1+3)^h=4^h$.
If $S_h=\sum_w E_w$, the two extensions give
$S_{h+1}=4S_h+4^h$. With $S_0=0$, induction yields
$S_h=h4^{h-1}$ for $h\ge1$.

Every length-$h$ parity word corresponds to exactly one integer
residue modulo $2^h$: induction successively solves one binary bit,
using that the preceding branch multiplier is odd. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) An odd-step
progression therefore visits each word once in every $2^h$
consecutive indices, in either orientation. Replacing every starting
$z$ by its upper bound $Z$ bounds the sum over a complete period by

$$
\frac{4^hZ+h4^{h-1}}{2^h}=2^h(Z+h/4).
$$

All these branch values are positive. The remaining partial period
has distinct words, so its sum is bounded by the same complete sum.
Dividing by $N$ and using $\lceil N/2^h\rceil\le N/2^h+1$
proves the mean bound. No independence of state size and word is
assumed; every branch was bounded separately by the same $Z$.

The theorem concerns a finite set and one clock. It supplies neither
a favorable lower bound relative to a selected expanding input nor
one persistent divergent original. The
[[research/g2_original_source_carry/bank_averaging|positive finite-floor family]]
shows that the ratio of this mean to the input can tend to zero.
The parity-bijection mechanism is also available for other odd
multipliers, so averaging alone cannot distinguish the controls.
