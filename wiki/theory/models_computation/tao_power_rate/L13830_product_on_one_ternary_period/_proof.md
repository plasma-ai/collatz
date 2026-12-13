---
name: theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_proof
desc: |
  Partition the maximizing sources into progressions.
  Control the first terms on short intervals by
  injectivity at each earlier odd depth. Charge all
  increases to sources above the old cutoff.
tags: []
sources: []
created: 2026-12-13T10:08:50Z
updated: 2026-12-13T10:08:50Z
---

# theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_proof

[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_index|..]]

***

## One period of targets

A path of length $k$ has reward equal to the product
of $1+1/(3x)$ at its $k$ departures. At one the
unique maximum is $(4/3)^k$, by bounding every factor.
At $v>1$ one cannot occur on the path. Thus
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|the proof of L13828]]
applies there without modification.

Write $W_k$ for the set of $x_k(v)$ over all units $v$.
Every prefix of a maximizing path maximizes at its own
target, since an improvement persists on appending the
rest of the path. In particular $W_{k+1}\subseteq W_k$.
For $0\le j\le k$ the map $S^j$ is injective on $W_k$
by uniqueness.

For a fixed sequence of gaps the offset
$M=v-3^k2^{-H_k(x)}x$ is nonnegative and independent
of $v$. Indeed the forward steps are affine, with
additive term $2^{-g}$ at gap $g$. At fixed $v$ the
greatest offset gives the greatest reward $v/(v-M)$.
Admissibility of an inverse sequence depends only on
the target modulo $Q_k$. At each inverse step replace
$w$ by $(2^gw-1)/3$, checking divisibility and that
the result is a unit. At a positive unit target a
divisible numerator gives a positive odd quotient.
Each division consumes one ternary digit, leaving
one more digit for the final unit test. Thus the
maximizing sequence of gaps is the same throughout
each target class.

For $v\in V_k$ and $x=x_k(v)$ put $L=6\cdot2^{H_k(x)}$.
The sources for $v+jQ_k$, $j\ge0$, are $x+jL$ since
$2^{H_k(x)}3^{-k}Q_k=L$. Also
$$
           0<x/L=(v-M)/Q_k<1.
$$
These progressions are disjoint by determinism. Hence
$E_k$ has $2\cdot3^k$ terms and contains every member
of $W_k$ through $2^k$.

## A count uniform in location

For $0\le l\le k$ take a half-open interval of length
$2^l$. Its positive integers have distinct parity words
of length $l$ under $T$. In fact a fixed parity word
gives an affine formula with linear coefficient
$3^j/2^l$, with $j$ the odd count. Equal words force
the two starts to agree modulo $2^l$.

Words with more than $3l/5$ odd steps number at most
$2^{lH_2(3/5)}$, where
$H_2(t)=-t\log_2 t-(1-t)\log_2(1-t)$. This follows
by giving the odd letter probability $3/5$ and
multiplying the letter probabilities. Each counted
word has weight at least $2^{-lH_2(3/5)}$.

For fixed $j\le3l/5$, the images after $l$ shortcuts
lie in an interval of length at most $2\cdot3^j$.
The linear term varies by at most $3^j$. In the
additive term the contribution of shortcut $i$,
$1\le i\le l$, is at most $3^j2^{i-1-l}$.
On starts in $W_k$ these images are distinct. Indeed
the odd part of the image equals $S^j x$ and $S^j$
is injective there. Summing over $j$ gives $O(3^{3l/5})$
images. Both $H_2(3/5)$ and $(3/5)\log_2 3$ are
below $39/40$. This proves a count $O(2^{39l/40})$
in the original interval.

Rounding up to the next power of two gives (1) through
$Y=2^k$, allowing one more point for an included
endpoint. For $2^k<Y\le2^{2k}$ use pieces of length
$2^k$ to obtain $O(Y2^{-k/40})=O(Y^{79/80})$.
For $Y>2^{2k}$ use $2\cdot3^k\ll Y^{79/80}$.

## Nested intervals of real numbers

For a unit $x$ set
$$
 b_n(x)=
 \begin{cases}
 x(R_n(S^{n+1}x)-1)&x\in W_{n+1},\\
 0&\text{otherwise}.
 \end{cases}                                                   \tag{3}
$$
Then $0\le b_{n+1}(x)\le b_n(x)\le1/3$. For the upper
bound compare the longer path with its suffix. For
monotonicity, if $x\in W_{n+2}$, keep the last edge
and maximize the shorter path to its initial point.
This gives $R_{n+1}(S^{n+2}x)\le R_n(S^{n+1}x)$.
Loss persists in all subsequent comparisons.

For each fixed $x$ the width in (3) eventually equals
its limit $b(x)$. At one it is $1/3$. Any other source
reaching one eventually loses to one. Elsewhere use
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828 (5)]],
which gives a fixed ratio strictly above one for a
source winning at every depth. In particular the
positive widths are exactly at the permanent maximizers.

By (1), summing first over $Y<x\le 2Y$ and then over
successive doublings gives
$$
     \sum_{x\in E_k,\ x>Y}1/x\ll Y^{-1/80}
                              \qquad(Y\ge1).                  \tag{4}
$$
The same estimate holds for permanent maximizers since
each finite subset is in $E_k$ for all sufficiently
large $k$.

Now $\ln P_n$ sums $\ln(1+b_n(x)/x)$ on $E_{n+1}$.
For any fixed cutoff its terms through the cutoff
eventually stabilize, counting absent terms as zero.
Use (4) for the rest. The limiting sum is $\ln P$
by [[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828 (2)]] and
the term $\ln(4/3)$ from one.

When passing from $n$ to $n+1$, all terms through
$2^{n+1}$ can only decrease by (3) and the inclusion
of small winners among the first terms. Above that
cutoff the whole new sum is $O(2^{-(n+1)/80})$ by
(4). Summing this geometric bound proves (2). The
test for convergence follows from the characterization
of $P$ in L13827.
