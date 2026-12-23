---
name: theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/_proof
desc: |
  Average the weights of chains of predecessors over complete
  ternary residue systems. Compare two finite vectors with the
  exact transfer using v below and v minus one above.
tags: []
sources: []
created: 2026-12-23T04:43:04Z
updated: 2026-12-23T04:43:04Z
---

# theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/_proof

***

This proves [L14460](_index.md) from the predecessor equation and
two [finite integer comparisons](evidence/_index.md).

## 1. Active targets

Split $S$ into $C$ and $D$ of residues $1$ and $5$ modulo six.
The only odd integer projecting to $(1,u)$ is $2u-1$. Thus a
source $v$ contributes exactly when
$$
 3v=2^\ell(2u-1)+1,\qquad \ell\ge1.
$$
For $u\in D$ the right side is one modulo three, so $R_p(u)=1$.
For $u\in C$, $\ell$ must be odd. Multiplication of the three
odd powers $2,8,5$ modulo nine by $2u-1$ permutes them. The
residues $2,5$ give sources in $C,D$ respectively and the third
gives a multiple of three. Each allowed class therefore occurs
once per six exponents. All these sources are odd and $v>u$,
since
$$
 3(v-1)=2^{\ell+1}(u-1)+2^\ell-2.
$$

Write $u=1+3x$ and $i=x\bmod 3$ in $\{0,1,2\}$. The $C$
sources have $\ell=2i+1+6k$ for $k\ge0$, by substitution
modulo nine. For these put
$$
 y_\ell(x)=\frac{2^\ell(1+6x)-2}{9}=\frac{v-1}{3},\qquad
 w_\ell(p)=(3/2^{\ell+1})^p,\qquad
 T_p f(x)=\sum_{k\ge0}w_{2i+1+6k}(p)f(y_{2i+1+6k}(x)).
$$
Two different comparisons follow from the same edge equation,
$$
 (u/v)^p>w_\ell(p),\qquad
 ((u-1)/(v-1))^p\le w_\ell(p).
$$
They hold for $D$ sources as well.

## 2. Average and failure of uniformity

For $x=i+3z$ the function $y_\ell(x)$ is affine in $z$ with
slope $2^{\ell+1}$, hence permutes the residues modulo $3^r$
for each $r\ge0$. Consequently $T_p$ takes functions of $x$
modulo $3^r$ to functions modulo $3^{r+1}$, multiplying their
uniform mean by
$$
 \frac13\sum_{\ell\ge1,\ \ell\ {\rm odd}} w_\ell(p)
   =\lambda(p).
$$
In particular $T_p^t1$ has mean $\lambda(p)^t$. The actual
normalized contribution at depth $t\ge1$ strictly exceeds
$T_p^t1(x)$ by restricting to $C$ chains and multiplying the
first weight inequalities. For $u=1+6a$ the $x=2a$ cover all
residues modulo $3^N$. Summation proves the claimed strict
average, including depth zero with equality there.

The reciprocal $3((4/3)^p-3^{-p})$ of $\lambda$ increases
from zero to infinity. At $57/214$ the integer check gives
$\lambda>1$. At $109/400$ the upper vector below has positive
mean and implies $\lambda<1$ by averaging. Thus the root lies
in the stated interval. For $p\le p_*$ the sum giving the
lower bound on the mean is at least $N+1$.

## 3. Pointwise and uniform bounds

Put $p_-=33/125$, $p_+=109/400$, $m=3^{10}$. The supplied
positive vectors $l,h$ indexed from zero modulo $m$ obey
$$
 T_{p_-}l\ge l,\qquad T_{p_+}h\le(4999/5000)h,\qquad
 \max h\le12\min h.
$$
These are inequalities at every $x$ modulo $3m$, comparing
with the vector entry at $x\bmod m$. For each of the three
initial digits take the first $18$ terms. Round their weights
down for $l$ and up for $h$ to multiples of $10^{-12}$.
For $l$ drop the rest. For $h$ add $3/2$ times the next
rounded upper weight times $\max h$, rounding up again.
Indeed $64^{109}>3^{400}$ gives ratio $64^{-p_+}<1/3$.
The [integer check](evidence/_index.md) proves the displayed
bounds with these replacements.

At $p_-$ every $C$ target receives normalized weight at least
$T_{p_-}^t1(x)\ge l(x)/\max l$ at every depth. This proves
pointwise divergence.

For $p=p_+$ normalize instead with $(u-1)^p$. The initial
normalized input is at most one. A contribution from $D$ can
occur only at the last backward edge because $D$ has no
predecessors. Its total normalized input into any $C$ row is
at most $3/2$ by the second comparison and the same geometric
ratio. After $t$ successive $C$ edges the combined normalized
input is at most
$$
 (5/2) T_p^t1(x)\le (5/2)\,12(4999/5000)^t.
$$
Sum in $t$ and restore $u^p$ by multiplying by
$(u/(u-1))^p\le7/6$. This gives $175000$. Every chain
contributes a power of the ratio of the target to the last
source. That ratio is at most one. Monotonicity therefore
extends both estimates to the claimed ranges.
