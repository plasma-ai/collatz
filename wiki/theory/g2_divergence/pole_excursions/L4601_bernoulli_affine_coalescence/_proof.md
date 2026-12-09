---
name: theory/g2_divergence/pole_excursions/L4601_bernoulli_affine_coalescence/_proof
title: "Bernoulli rational-affine companions coalesce or have unbounded discrepancy \u2014 argument"
desc: "Exact proof, controls and limitations of L4601."
tags: []
sources: []
created: 2026-10-26T21:36:42Z
updated: 2026-12-09T08:21:53Z
---

# Bernoulli rational-affine companions coalesce or have unbounded discrepancy — argument

***

Fix $a\ne0,b\in\mathbb Q$. Empty integrality domains may be discarded.
Let $e_t,f_t$ be the input and output bits. Under exact affine evolution,
$a_t=a3^{\sum_{i<t}(f_i-e_i)}$, so $k=-v_2(a_t)=-v_2(a)$ is invariant.

If $k\ge0$, integrality of $ax+b$ fixes a residue of $x$ modulo $2^k$;
this fixes only its first $k$ input parity bits. Compose the current affine
map with the inverse of the actual $k$-step input branch, writing

$$
y_t=\alpha_t x_{t+k}+\beta_t.
$$

Here $\alpha_t$ is a 2-adic unit and $\beta_t$ is integral. Both are
determined before the fresh input bit $e_{t+k}$ is read. In particular

$$
f_t=e_{t+k}\mathbin{\mathrm{XOR}}(\beta_t\bmod2).
$$

If $k<0$, put $h=-k$. The next $h$ output bits are fixed by $b_t$ modulo
$2^h$, since $a_t$ is divisible by $2^h$. Composing those output branches
instead gives $y_{t+h}=\alpha_t x_t+\beta_t$ with unit slope and an
integral offset predictable before $e_t$. The same argument applies.

In either alignment let $I_t$ indicate that the predictable offset is odd.
The shifted count discrepancy is

$$
\sum_{t<N}I_t(1-2E_t),                              \tag{1}
$$

where each selected $E_t$ is a fresh Bernoulli$(\rho)$ bit. The synchronous
and shifted discrepancies differ by at most the fixed clock displacement.
At successive selected times, the signs in (1) have the fresh-bit law. On
the event of infinitely many selections their partial sums obey the usual
bounded-increment martingale strong law: after subtracting mean $1-2\rho$
per selected bit, their average tends to zero. This follows, for example,
from the exponential bound for bounded independent fresh signs applied to
the first $j$ selected exposures and summation of its exponentially small
exception probabilities. For $\rho=1/2$ the selected fair walk is almost
surely unbounded. One can see this without a limit theorem: for each fixed
finite interval, a fixed-length run of equal signs has a uniformly positive
chance to leave it, and successive attempts force eventual exit.

Thus infinitely many selections give the asserted drift when biased and
cannot give a bounded discrepancy when unbiased. Finitely many selections
give identical aligned parity tails. Parity coding is injective on $\mathbb
Z_2$, because each initial $j$-bit word specifies one residue modulo $2^j$.
(This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
The aligned orbit values therefore agree from that time onward.

Conditioning on the initial integrality cylinder does not change future fresh
bits. Taking the countable union of exceptional null sets over all rational
$a\ne0,b$ proves the simultaneous assertion.

The proof uses the fresh-bit law, not ordinary positivity. It cannot exclude
a companion of one specified ordinary integer: all ordinary integers form a
countable set, outside the reach of an almost-sure exclusion. Constants $a=0$
are not included. The same argument works for any odd multiplier and odd
additive term, including the two cousins. It is a boundary for universal formal
suppliers, not a Collatz-specific descent mechanism.
