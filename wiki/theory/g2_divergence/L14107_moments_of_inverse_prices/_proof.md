---
name: theory/g2_divergence/L14107_moments_of_inverse_prices/_proof
desc: |
  Split at the last jump of the odd representative.
  For the converse a single word witnesses slow decay.
tags: []
sources: []
created: 2026-12-19T03:25:12Z
updated: 2026-12-19T03:25:12Z
---

# theory/g2_divergence/L14107_moments_of_inverse_prices/_proof

[[theory/g2_divergence/L14107_moments_of_inverse_prices/_index|..]]

***

## Reversing a fixed layer

Use the notation of the card. Write $a_i$ for the representative of $(g_i,\ldots,g_1)$ and
$z_i=C^i/a_i$. Reversal preserves each marginal
$\mathbb E z_i^p=B_i^\sigma(p)$ but can change the joint law.
With $a_0=1$, the congruence and parity give
$$
2^{g_i}a_i=3a_{i-1}+\sigma+2j_i3^i,\qquad j_i\ge0,
$$
since $0<3a_{i-1}+\sigma<2\cdot3^i$. Call $i$ a jump date if $i=0$
or $j_i>0$. At a jump $i\ge1$ we have
$z_i\le2^{g_i-1}(C/3)^i$. Summing over $g_i$ gives, for $0<p\le1$,
$$
\mathbb E[z_i^p\mathbf1_{\{i\text{ is a jump date}\}}]
\le\frac{2}{3-2^p}(C/3)^{ip}. \tag{1}
$$
This also bounds the term at zero.

## Continuation without a jump

Given the first $i$ gaps and $y=a_i$, avoiding a jump requires exactly
$g_{i+1}=v_2(3y+\sigma)$, the exponent of two in $3y+\sigma$.
The next representative is then the next odd site of $T_\sigma$.
For $h$ such returns from $y$, let $a$ be the endpoint and $e_h$
the number of even departures. The probability of this continuation
is $(2/3)^h3^{-e_h}$. For plus, $a\ge y(3/2)^h2^{-e_h}$.
For minus, $a\ge y2^{-e_h}$ because $(3u-1)/2\ge u$ for $u\ge1$.
Thus the probability times $(z_{i+h}/z_i)^p=(C^h y/a)^p$ is at most
$$
 R_\sigma(p)^h\rho_p^{e_h},\qquad
 \rho_p=2^p/3,\quad R_-(p)=2C^p/3,\quad
 R_+(p)=R_-(p)(2/3)^p=2^{(s-1)(sp-1)}. \tag{2}
$$

Partition the words at depth $n$ by their last jump date $i$.
Apply (2) conditionally with $h=n-i$, then (1). When $R_\sigma(p)<1$,
discarding $\rho_p^{e_h}\le1$ leaves two summable geometric series
in $i,h$. Subadditivity gives
$\mathbb E W_\sigma^p\le\sum_n B_n^\sigma(p)$ for $0<p\le1$.
For minus, $R_-(\delta)=1$. An initial run of exactly $m$ unit gaps
has probability $(2/3)^m/3$ and gives $A_m^-=1$ since $T_-(1)=1$.
These disjoint events force divergence for all $p\ge\delta$.

## The positive endpoint

For plus at $\alpha$, $R_+(\alpha)=1$. Each run of $q$ odd steps
from $u$ multiplies $u+1$ by $(3/2)^q$, so $2^q\mid u+1$ and
$q\le\log(u+1)$. The run increases this logarithm by a factor at
most $s$. Even steps decrease it. Hence at most $s^k\log(y+1)$
odd sites have exactly $k$ preceding even steps. Since
$s\rho_\alpha<1$ by $s<8/5$ and $2^\alpha<8/5$,
$$
\sum_{h\ge0}\rho_\alpha^{e_h}
\le\frac{\log(y+1)}{1-s\rho_\alpha}
\le\frac{1+si}{1-s\rho_\alpha}.
$$
Summing against (1) proves the endpoint assertion.

## The equivalent bounds

Under 1, $e_h\ge ch-D(3+si)$ since $b(y)\le2+si$.
For $i\le cn/[2(c+sD)]$ this gives $e_h\ge cn/2-3D$.
The other jump dates have exponentially small total by (1).
Thus (2) at $\alpha$ gives 2. Since $Z_n^+\le C^n$,
$B_n^+(p)\le C^{n(p-\alpha)}B_n^+(\alpha)$ for $p>\alpha$.
Exponential decay persists for $p<1$ sufficiently close to $\alpha$,
giving 3 by subadditivity. Statement 3 implies 4.

If 1 fails, $(E_t(x)+b(x))/t$ has infimum zero over $x,t\ge1$.
Take a sequence approaching zero, necessarily with $t\to\infty$.
Remove initial halvings to obtain odd $y$. Stop at the last odd
input before $t$. This completes $n=t-E_t(x)-1\sim t$ odd returns
with $f\le E_t(x)$ even departures. At an odd departure the state plus one is multiplied by $3/2$.
At an even departure it decreases. This gives the endpoint bound $a\le(y+1)(3/2)^n<2\cdot3^n$ eventually
since $\log(y+1)=o(n)$.
Iterating the odd returns shows that their gaps in reverse order
give $A_n^+=a$, because $a$ is positive and odd and the initial term $3^n y/2^{n+f}$ vanishes modulo
$3^n$. This word alone gives
$$
B_n^+(p)\ge (2/3)^n3^{-f}(C^n/a)^p
\ge R_+(p)^n3^{-f}(y+1)^{-p}.
$$
For every fixed $p>\alpha$ this grows exponentially along the
sequence, ruling out 4.
