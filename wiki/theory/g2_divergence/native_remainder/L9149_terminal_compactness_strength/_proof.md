---
name: theory/g2_divergence/native_remainder/L9149_terminal_compactness_strength/_proof
title: Proof of L9149
desc: Bounded terminal height for every even ordinary source is equivalent to Collatz; a fifth-power price would also give a quadratic-logarithmic stopping bound.
tags: []
sources: []
created: 2026-10-28T13:20:00Z
updated: 2026-10-28T13:20:00Z
---

# Proof of L9149

***

The count and carry bounds of
[[theory/g2_divergence/native_remainder/L9148_native_terminal_consumer/_proof|L9148]]
apply whenever the terminal heights of a pair are bounded.

Suppose compactness holds for every even $r\ge4$, and take the least
positive integer $n$ not reaching 1. It must be odd and at least 3.
Put $r=n+1$ and $m=(n-1)/2$. The smaller $m$ reaches 1, so its shifted
orbit $Y$ eventually lies in $\{2,3\}$. Bounded $K,B$ and
$z_t=3^{K_t}Y_{t-1}-B_t$ bound the ordinary source. Its deterministic
integer orbit is therefore eventually periodic.

Bounded $K=O-V$ forces the source cycle's one frequency to be $1/2$,
the frequency of the output cycle. If its length is $\ell$, it has
$\ell/2$ odd original states. None is 1, and each odd original $x\ge3$
has $T(x)/x=(3+1/x)/2\le5/3$. Each even step has ratio $1/2$.
The cycle product is at most $(5/6)^{\ell/2}<1$, contradicting its
return to its initial value.

Conversely, if Collatz holds, both shifted orbits reach $\{2,3\}$.
Their counts increase by one every two steps. Hence $K,B,w$ are
eventually two-periodic, and the initial finite segment has finite
height. This proves the equivalence.

For the quantitative implication assume the fifth-power price, which
in particular implies compactness and therefore termination. Write
$\tau(n)$ for first hitting time, $o(n)$ for its odd count, and
$h(n)=o(n)-\tau(n)/2$. For odd $n\ge3$, put $m=(n-1)/2$.
On the common cyclic tails, counting the possible last half-cycle gives

$$
0\le K_t-(h(n)-h(m))\le1.
$$

Using $C=(n+1)^5$ in L9148 yields an integer bound
$H<10\log_3(n+1)+3$. Indeed the first logarithm in its definition is
$10\log_3(n+1)+\log_3(18/5)$ and dominates the second for $n+1\ge4$.
Thus $|h(n)-h(m)|\le10\log_3(n+1)+4$.
For even $n$, $h(n)=h(n/2)-1/2$. At most
$L=\lceil\log_2(n+1)\rceil$ halving reductions reach 1, giving
$|h(n)|\le A=L(10\log_3(n+1)+4)$.

Before reaching 1 every odd original is at least 3. Multiplication of
the actual step ratios gives

$$
\tau(n)\log2=\log n+o(n)\log3+E,\qquad
0\le E\le o(n)\log(10/9).
$$

Substitute $o=\tau/2+h$ and move the time term to the left. Since
$\log2-\tfrac12\log(10/3)=\tfrac12\log(6/5)>0$,

$$
\tau(n)\le
\frac{\log n+|h(n)|\log(10/3)}{\tfrac12\log(6/5)}.
$$

This is the asserted conditional bound. No infinite compactness or
fifth-power estimate is supplied. The cycle-product inequality uses
the positive plus-three multiplier; the analogous five-multiplier
product with half odd steps need not contract.
