---
name: theory/g0_cycles/L2543_local_block_numerator_range/_proof
desc: "Extremal prefix sums give sharp block endpoints; deterministic literal valuations give injectivity and a unit prefactor gives the modulus bound."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2543_local_block_numerator_range/_proof

For each proper prefix of length j, positivity bounds its sum between
$j$ and $B-h+j$. Placing all excess in the last exponent minimizes
all proper prefixes simultaneously and gives

$$
C_{\min}=\sum_{j=0}^{h-1}3^{h-1-j}2^j=3^h-2^h.
$$

Placing the excess in the first exponent maximizes every nonempty
proper prefix and gives

$$
C_{\max}=3^{h-1}+2^{B-h+1}(3^{h-1}-2^{h-1}).
$$

Both formulas include $h=1$. Suppose two blocks with the same counts
had equal C. They would have the same rational fixed point
$C/(2^B-3^h)$. Every cyclic numerator is odd, so its actual accelerated
orbit has exactly the prescribed valuations. A deterministic orbit
from the same point cannot have two distinct length-h words. This
proves injectivity, whether the fixed point is positive or negative.

In the full cyclic numerator, only the internal terms of the edited
block change. Prefixes after it are unchanged because its total B is
unchanged. Factoring out the common entry prefix and remaining powers
of three gives

$$
\Delta N=2^{S(i)}3^{K-i-h}\Delta C.
$$

For $G\mid|D|$, the displayed prefactor is a unit modulo G because
$D=2^A-3^K$ is coprime to six. A changed block has nonzero
$\Delta C$ by injectivity; divisibility by G then implies

$$
G\le|\Delta C|\le C_{\max}-C_{\min}
=(2^{B-h+1}-2)(3^{h-1}-2^{h-1}).
$$

Differences from two disjoint edits add, so no conclusion about their
joint cancellation follows from this single-block bound.
