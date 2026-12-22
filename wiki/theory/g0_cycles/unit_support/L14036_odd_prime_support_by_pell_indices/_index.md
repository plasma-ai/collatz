---
name: theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices
desc: |
  A count of odd indices in each Pell sequence bounds
  the number of odd sites by the size of their prime
  support. The support has size at least 17 with the
  descent checks of L13889.
tags: []
sources: []
id: L14036
statement: |
  On positive shortcut T let K count the odd sites in
  a least period of a cycle other than {1,2}. Let w
  count the distinct primes dividing the product of
  those odd sites. Then K<=(w+3)2^(w-1). The two
  finite descent checks in L13889 imply w>=17.
  Separately, if the least odd site is at least 2^69
  then w>=33. This condition holds under H(2^71).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13889]
created: 2026-12-17T06:38:18Z
updated: 2026-12-19T22:09:17Z
---

# theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_proof|_proof]]: At each normalized index above one, two cyclotomic
factors supply distinct new primes. Separate the
least row of each squarefree part on a rotation grid.

***

**The count uses one least period.** It bounds the number of
odd sites using only the set of their prime divisors. The lower
bounds on that set combine this count and geometric spacing
with a minimum on the cycle.

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
In a positive integer cycle other than $\{1,2\}$, let $n$ be the least
period, $K$ the number of odd states in that period and $w$ the number
of distinct primes dividing their product. Then
$$
 K\le (w+3)2^{w-1},\qquad w\ge17.
$$
The count for $K$ is elementary. The floor of 17 uses two finite descent
checks in L13889. Separately, if the least odd state is at least
$2^{69}$, then $w\ge33$. This applies in particular under the
hypothesis that every positive start through $2^{71}$ reaches one.

## Roadmap

The support bound leaves cycles with larger prime support open.
