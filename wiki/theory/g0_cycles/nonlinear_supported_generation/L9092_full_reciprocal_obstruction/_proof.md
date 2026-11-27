---
name: theory/g0_cycles/nonlinear_supported_generation/L9092_full_reciprocal_obstruction/_proof
desc: "Proof and exact scope of L9092."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9092_full_reciprocal_obstruction/_proof

***

Consecutive states in a unit-offset ordinary cycle are coprime: a
common divisor divides the offset 1 or $-1$. In particular the gcd
of all states is 1. Put $L=\operatorname{lcm}(n_0,\ldots,n_{k-1})$.
If all $P/n_i$ are integers, then $P$ is an integer multiple of $L$.
The gcd of the integers $L/n_i$ is 1, so target coprimality forces
$P=L$.

For each prime $p\mid L$, let $J_p$ be the source indices where
$p\mid n_i$, and let $I_p$ be those where $v_p(n_i)=v_p(L)$.
The source cycle has coprime neighbors, so $J_p$ is an independent
set in its $k$-cycle and $|J_p|\le\lfloor k/2\rfloor$.

In the proposed reciprocal target, a state $L/n_i$ avoids $p$
exactly when $i\in I_p$. Each target edge must have an endpoint
avoiding $p$, so $I_p$ covers every edge of its cyclic order.
Thus $|I_p|\ge\lceil k/2\rceil$. Since $I_p\subseteq J_p$, this
forces even $k$ and equality throughout. A maximum independent set
of an even cycle is one alternating half. Therefore $I_p=J_p$ is
one source parity class, and the exponent of $p$ is its fixed maximal
value at every state of that class and zero on the other class.

Doing this for every prime of $L$ shows that all even-indexed source
states agree and all odd-indexed source states agree. This contradicts
primitivity at $k\ge3$. If $L=1$, all states are 1 already.

The native M5 control has period two and its reciprocals merely
rotate $(5,7)$. The reciprocal sets of M17, F13 and F17 have no
coprime pair. The theorem concerns the complete reciprocal state
set; proper subsets, divisors and other nonlinear selections are
outside its hypotheses.
