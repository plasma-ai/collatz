---
name: theory/g0_cycles/L1075_forcing_59_short_cycle_control/_proof
desc: "The 3x+59 map has six nontrivial primitive odd cycles of length six and no shorter nontrivial cycle, obstructing forcing-equivariant descent. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1075_forcing_59_short_cycle_control/_proof

***

For any positive $3x+59$ cycle of odd length $K$ and exponent
total $A$, the product identity gives

$$
2^A=\prod_{j<K}(3+59/x_j)\le62^K<2^{6K}.
$$

Therefore $K\le A<6K$ is a complete finite range for each $K\le6$.
For each positive composition $w$ in this range, closure is exactly
$(2^A-3^K)\mid59\rho(w)$, with positive conductor. The retained
finite proof enumerates these compositions, removes repeated words,
and identifies cyclic rotations by their lexicographically least word.
Its resulting set is exactly the seven displayed words.

The six length-six words have total ten and starting values
$133,149,181,245,221,217$, respectively; direct substitution checks
their positive odd cycles. The length-one cycle is 59. No nontrivial
cycle of smaller odd period occurs in the exhaustive range, proving
the claimed obstruction to a rule uniform in the forcing constant.

The six possible target numerators at length three and total five are
$19,23,29,31,37,49$, none divisible by $D=2^5-3^3=5$.
The plus factor is $M=59$, which the forcing absorbs. With forcing
one the same words are rational, not integer, and their maximum
absolute half discrepancy is at most two. They do not establish
sharpness of any gcd condition for positive integer $3x+1$ cycles:
[[theory/g0_cycles/L1068_rational_shift_crossing_exclusion/_index|L1068
already excludes those forcing-one words]].
The control leaves a rule specifically consuming full $+1$ integer
closure open.
