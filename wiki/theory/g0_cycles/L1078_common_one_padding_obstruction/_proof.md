---
name: theory/g0_cycles/L1078_common_one_padding_obstruction/_proof
desc: "Common exponent-one padding never makes the first adjacent excursion into a literal block, even with integral local averaged endpoints. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1078_common_one_padding_obstruction/_proof

***

Every positive word of length $n$ and total $n+1$ has exactly
one exponent two. If that exponent occupies position $j$, its
numerator is the all-one numerator plus
$\sum_{i>j}3^{n-1-i}2^i$. These sums strictly decrease as $j$
increases. Thus $f$ has the largest numerator and $e$ the next
largest. Their weighted average, with both weights positive for
every integer $H$, lies strictly between these two adjacent values.
It cannot be a numerator of the required length and total.

For an integer-path control take

$$
x:347\to521\to391\to587\to881,\qquad
y:41\to31\to47\to71\to107.
$$

Their exact exponent words are $(1,2,1,1)$ and $(2,1,1,1)$.
The initial and final height-three averages are 75 and 193, with
$2^5\cdot193=3^4\cdot75+101$. The only literal numerators at
length four and total five are $65,73,85,103$, excluding 101.
The local paths satisfy actual integer valuations and inverse lifts.
They are not a positive integer cycle, so the example does not
refute a correction that uses global periodic closure.

This obstruction concerns common-one padding with the same averaged
boundary. It leaves the different padded pattern of
[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_index|L1077]]
and corrections that change the target start available.
