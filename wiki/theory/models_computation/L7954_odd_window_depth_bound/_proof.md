---
name: theory/models_computation/L7954_odd_window_depth_bound/_proof
desc: |
  Proof of L7954, with its hypotheses, controls and exact limitations.
tags: []
sources: []
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T16:26:47Z
---

# theory/models_computation/L7954_odd_window_depth_bound/_proof

***

## Literal paths and the harmonic correction

Fix $a,c,y$ as in the statement and a literal path of length $m$, with
$k$ odd inputs. If $m=0$ the finite bounds hold directly. Otherwise all
values are distinct. A repeated predecessor would make the subsequent
orbit periodic before its first arrival at the larger value $y$.
Thus $m\le y-1$, and the odd inputs are distinct positive odd integers.

Put $L=\log_2 a$. The multiplicative telescope and $y>x_0$ give

$$
m<kL+G_a(k),\qquad
G_a(k)=\sum_{j=0}^{k-1}\log_2\left(1+\frac1{a(2j+1)}\right)
\le\log_2(k+1)\le Q.
$$

For $c=1$, order the distinct odd inputs to obtain the first upper
bound; the product estimate follows termwise from
$1+1/(a(2j+1))\le1+1/(j+1)$. For $c=-1$ the actual correction is
negative, so the same upper bound applies. No lower bound on the
minimum of the path is assumed.

## Fixed-odd-count windows

Let $K,\ell,Q$ be as in the statement. If $k\le K$, the finite
bounds follow immediately from $m<kL+Q$ and $L\le\ell/K$.
Suppose $k>K$, and list the odd input positions as
$t_0<\cdots<t_{k-1}$. For $0\le i<k-K$ take the word from
$t_i$ up to but not including $t_{i+K}$. It starts with $1$, contains
exactly $K$ ones, and has length $d_i\ge K$. Each inter-odd gap
occurs in at most $K$ windows, hence

$$
\sum_i d_i\le Km.
$$

Call a window short if $d_i\le\ell$, and let $s$ count these.
For a fixed short word $w$ of length $d$, affine iteration gives

$$
2^d x_{t_{i+K}}=a^K x_{t_i}+r_w.
$$

The correction $r_w$ includes the sign $c$. Since $2$ is invertible
modulo $a^K$, $w$ fixes its ending integer modulo $a^K\ge y$.
Two occurrences of $w$ would have congruent ending values in
$[1,y)$, forcing equal actual values and contradicting injectivity.
Thus all short words are different, and

$$
s\le\sum_{d=K}^{\ell}\binom{d-1}{K-1}=\binom{\ell}{K}.
$$

There are $k-K$ windows; each long one has length at least
$\ell+1$. Therefore

$$
\sum_i d_i\ge(k-K)(\ell+1)-s(\ell+1-K).
$$

Combine the last inequality with $\sum_i d_i\le Km<KkL+KQ$:

$$
k(\ell+1-KL)\le K(\ell+1+Q)+s(\ell+1-K).
$$

The coefficient on the left is at least one. Substituting the bound
on $s$ gives $k\le B_k$. Now $m<kL+Q$ and $L\le\ell/K$
give $m\le B_m$.

## Asymptotics and scope

Since $\ell=KL+O_a(1)$, Stirling's estimate at the fixed ratio
$1/L$ gives

$$
\binom{\ell}{K}=O_a\left(\frac{a^{K H(1/L)}}{\sqrt K}\right).
$$

Also $a^K<ay$ and $K=O_a(\log(y+1))$. The binomial coefficient
is multiplied by $O_a(K)$ in $B_k$, while the other terms are
$O_a(K^2)$ and $\ell/K$ is bounded. This proves the power bound.
For odd $a\ge3$, $\log_2 a\ne2$, so $H(1/L)<1$.

The exponents are approximately $0.9499555272$ for $a=3$ and
$0.9860887958$ for $a=5$. Integrality enters at the actual window
endpoints in $[1,y)$; an ensemble density cannot supply that step.
The proof covers all crossings and additive corrections. It also
preserves control cycles: repeated turns around a cycle are not
literal paths below a new endpoint. This is a power bound, not a
logarithmic depth bound or a boundedness theorem.
