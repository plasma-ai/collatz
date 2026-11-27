---
name: theory/models_computation/burst_compression/L4464_no33_signed_deposit_floor/_proof
title: "A positive floor after forbidding consecutive threes"
desc: "The block maps 2 and 32 increase positive deposits after the short initial cases."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# A positive floor after forbidding consecutive threes

***

Start with $\rho=0$ and apply $f_2(\rho)=(9\rho+1)/8$ or
$f_3(\rho)=(27\rho-1)/16$ along the depth word.
Here $\rho=E/2^L$: the local deposit recurrence is
$E_{i+1}=3^{k_i}E_i+\sigma_i2^{L_i}$, where $\sigma_i=1$ for
$k_i=2$ and $\sigma_i=-1$ for $k_i=3$, and $L_{i+1}=L_i+k_i+1$.
If the first letter is 2, the value becomes $1/8$, and each branch maps
$[1/8,\infty)$ into itself, increasing its argument by a factor at least
$9/8$.

If the first letter is 3 and the word stops, the magnitude is $1/16$.
Otherwise the next letter is 2, leaving $7/128$. Parse what remains into
blocks 2 and 32, with a possible terminal 3. The maps of those blocks are

$$f_2(\rho)=(9\rho+1)/8,\qquad
  f_{32}(\rho)=(243\rho+7)/128.$$

Both increase every positive argument. A terminal 3 leaves at least

$$\frac{27(7/128)-1}{16}=\frac{61}{2048}.$$

All earlier possibilities are larger. The word 323 attains equality.
Every contiguous subword is again no-33, so multiply this bound over the
groups. The ordinary positive source has primitive core at least one.
The full signed product is $\operatorname{core}_{2,3}(u_0)
\prod_\ell |E_\ell|/2^{\sum_\ell L_\ell}$: every local E is odd and a
3-adic unit, while the grouped total is $2^{\sum L_\ell}u_r$ with u_r odd.
This proves the product floor. Reversing both additive signs gives the
same absolute floor and excludes no 3x-1 cycle.

An aperiodic formal word exists, for example by mapping Thue-Morse symbols
0 and 1 to 2 and 32. Its burst multipliers exceed one and its depths are
bounded. The argument asserts neither an ordinary positive infinite seed
for it nor a counterexample to the integer-only supplier. The unresolved
integer exclusion is [[theory/models_computation/burst_compression/L4465_no33_integer_separation/_index|L4465]].
