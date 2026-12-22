---
name: theory/g0_cycles/L14096_sharp_denominators_for_four_primitive_circuits
desc: |
  Sharp logarithmic denominator bounds for primitive shortcut
  words with four cyclic runs of ones, for both conductor signs.
tags: []
sources: []
id: L14096
statement: |
  For a primitive cyclic binary shortcut word with four maximal
  odd runs, length n and K ones at zero-based a_1<...<a_K put
  Delta=2^n-3^K, rho=sum_i 3^(K-i)2^a_i, q=|Delta|/gcd(|Delta|,rho).
  For each eps>0, using Levin (2019) Theorem 3.2,
    log q >= (max(1/gcd(n,K),c)-eps) log|Delta| - O_eps(1).
  Take c=3/4 for positive Delta and c=1/2 for negative Delta.
  Both constants are sharp. The error constant is ineffective.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L14023]
created: 2026-12-18T02:00:48Z
updated: 2026-12-19T22:09:17Z
---

# theory/g0_cycles/L14096_sharp_denominators_for_four_primitive_circuits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14096_sharp_denominators_for_four_primitive_circuits/_proof|_proof]]: Count the zeros of four positive terms along
curves through the retained words. Separate paired cancellations
from minimal sums for positive conductor. For negative conductor
bound the number of pairs of zeros at two short distances.

***

Use natural logarithms. A shortcut word uses $x/2$ at a zero
and $(3x+1)/2$ at a one. Take a primitive cyclic word with
exactly four maximal runs of ones. Thus the word is no proper
power and, cutting at the start of a run, we can write it as
$1^{k_1}0^{\ell_1}\cdots 1^{k_4}0^{\ell_4}$ with all lengths
positive. Call each pair of runs a circuit. With $n$ letters
and $K$ ones at zero-based positions $a_1<\cdots<a_K$, put
$$
 \Delta=2^n-3^K,\qquad \rho=\sum_{i=1}^K 3^{K-i}2^{a_i},
 \qquad q=\frac{|\Delta|}{\gcd(|\Delta|,\rho)} .
$$
The periodic point is $\rho/\Delta$. Its reduced denominator
$q$ is independent of the cut by
[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|L14023]].
We prove for every $\varepsilon>0$ that
$$
 \log q\ge
 \left(\max\{1/\gcd(n,K),c\}-\varepsilon\right)\log|\Delta|
 -O_\varepsilon(1),\qquad
 c=\begin{cases}3/4&\Delta>0,\\1/2&\Delta<0.\end{cases}
$$
Both constants $c$ are sharp. L14023 gives $3/8$ for both
signs at four circuits. We use its reduction and improve the
count of nonzero values on each curve. The error constant
remains ineffective.

For positive conductor take singleton odd runs and successive
circuit lengths $A,A+1,A,A-1$ for $A\ge3$. For negative
conductor take the four pairs of odd and even lengths
$(a+2,1),(2,4),(a,2),(2,1)$ for $a\ge4$.
The proof computes both denominators. There is no uniform
conclusion for growing circuit count.

## Roadmap

The sharp bounds are for four cyclic runs of ones. Uniform
control as the number of runs grows does not follow.
