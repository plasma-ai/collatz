---
name: theory/g0_cycles/unit_support/L7877_coprime_cyclic_neighbor_budget/_proof
desc: |
  Author argument with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7877_coprime_cyclic_neighbor_budget/_proof

***

Let $h$ have coefficient weight one. Its nonempty jump set is
$T=\{j:h_{j-1}\ne h_j\}$, of size $J$. It cannot be empty for
$k\ge2$. Between jumps let the constant coefficient values be $x_s$
and the positive cyclic block lengths be $\ell_s$. Then

\[
 \sum_{s=1}^J\ell_s x_s=1,\qquad \sum_s\ell_s=k.
\]

Thus $\gcd(\ell_1,\ldots,\ell_J)=1$ and $J\ge2$. This consumes
integer coefficients and is not valid for an unrestricted rational
coefficient fiber.

Since states are pairwise coprime and prime to $2m$, every state prime
appears in just one cyclic difference $\delta_j=h_{j-1}-h_j$.
Its label is determined by whether that difference is zero and by
its parity when nonzero. A fixed nonempty jump set fixes the zeros.
Modulo two, the block-weight equation leaves $2^{J-1}$ block vectors.
The map to jump parities has kernel the constant block vectors.
Adding the all-one block vector changes weight parity exactly when
$k$ is odd, and changes dyadic-weight parity exactly when $A$ is odd.
Therefore there are at most $2^{J-1}$ labels for fixed $T$, or
$2^{J-2}$ when both $k,A$ are even. State prime powers with even
exponents can identify further patterns and only lower the count.

The conditional label injection in
[[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]]
turns these label counts into neighbor counts. The even numerator
condition fixes orientation, as in
[[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/_index|L7876]],
so both unit-gap signs are counted together.

To sum over admissible jump sets, weight a set $T$ by $x^{|T|}$.
For $d\mid k$, all its cyclic gaps are divisible by $d$ exactly
when the nonempty set lies in one residue class modulo $d$.
Its weighted count is $d((1+x)^{k/d}-1)$. Inclusion-exclusion over
prime divisors of the common gap gcd gives

\[
 \sum_{\gcd(\ell_s)=1}x^{|T|}
 =\sum_{d\mid k}\mu(d)d((1+x)^{k/d}-1).
\]

Putting $x=2$ and applying the factor $1/2$ or $1/4$ proves the
formula. For $k=2,3,4,5,6,7$, the first budgets are
$2,10,32,116,332,1086$; halve the even-$k$ entries when $A$ is even.
The exact subset calculation through $k=12$ and parity calculation
through $k=8$ are retained in the evidence.

A single-arc selector has $J=2$. For a fixed admissible pair of
endpoints, arbitrary winding therefore produces at most two eligible
accepted ratios, or one when both $k,A$ are even. Large coefficient
support is not large jump support. The negative cycle $(5,7)$ attains
its budget two. Each multiplier-five three-cycle has three rows
against budget ten. No occupied-label lower bound is proved.
