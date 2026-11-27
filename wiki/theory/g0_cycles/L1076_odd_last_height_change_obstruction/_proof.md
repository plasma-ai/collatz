---
name: theory/g0_cycles/L1076_odd_last_height_change_obstruction/_proof
desc: "A return block whose last signed height change is odd cannot have a literal Collatz numerator at its unchanged averaged boundary. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1076_odd_last_height_change_obstruction/_proof

***

Let $E_j,F_j$ be the two prefix sums. Modulo 3, in the ring
$\mathbb Z[1/2]$, only the last summand of each numerator survives:

$$
\rho(e)+2^h\rho(f)
\equiv2^{E_{n-1}}(1+2^{h+F_{n-1}-E_{n-1}})
=2^{E_{n-1}}(1+2^{h_{n-1}}).
$$

An odd last change makes $h_{n-1}$ have parity opposite to $h$.
For odd $h$, the denominator $1+2^h$ is divisible by 3 and this
numerator is a 3-unit, so $c$ is not 3-integral. For even $h$, the
denominator is a 3-unit and the numerator is divisible by 3. These
arguments include negative heights because powers of two are units
at 3. Every literal nonempty numerator $\rho(v)$ is a 3-unit,
so equality is impossible.

The hypothesis concerns the last height change of the entire replacement
block. It does not exclude a longer block padded by unchanged-height
steps; such blocks can have the exact corrections of
[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_index|L1077]].
The proof uses the multiplier 3 and the parity of the order of 2
modulo 3; no uniform statement for $5x+1$ is asserted.
