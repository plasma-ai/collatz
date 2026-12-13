---
name: theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_proof
desc: |
  Remove inverse gaps before comparing with the
  ordinary target. The same change of variable
  aligns all sources meeting at a fixed date.
  Truncate in the sources uniformly in both depths,
  then pass to the limit within each class.
tags: []
sources: []
created: 2026-12-13T10:56:02Z
updated: 2026-12-13T10:56:02Z
---

# theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_proof

[[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_index|..]]

***

## The shifted inverse equation

For a ternary unit $z$, removing the last gap gives
$$
 M_{n+1}(z)=\sup_g 2^{-g}(1+3M_n(I_gz)),\qquad
                  I_gz=(2^g z-1)/3,                           \tag{6}
$$
where $g\ge1$ and $I_gz$ must be a ternary unit.
Indeed the affine offset transforms by the indicated
rule. The test can be made on an ordinary unit lift
with $n+2$ prescribed ternary digits by L13832.
Taking the supremum over $n$ gives (6) with $M$ on
both sides, allowing infinite values.

For a positive odd $v$, $k\ge0$ and $t\in\mathbb Z_3$
put
$$
 R_{k,a}(v,t)=(M_{k+a}(v+3^k t)-v)_+/v
$$
with the same convention for $a=\infty$. We claim
$$
 R_{k,a}(v,t)=
 \sup_{S^k y=v}\frac{3^k}{2^{H_k(y)}v}
       \big(M_a(y+2^{H_k(y)}t)-y\big)_+.                       \tag{7}
$$
Here $y$ runs over all positive odds, $M_\infty=M$,
and an empty supremum in (7) is zero.

At $k=0$ the assertion is immediate. At depth $k+1$
a multiple of three as $v$ makes both sides zero.
Otherwise $I_g(v+3^{k+1}t)$ is ternary integral
precisely for gaps giving a positive odd
$w=(2^g v-1)/3$, hence $Sw=v$. Indeed divisibility
gives a positive odd quotient and $3w+1=2^g v$.
The shifted predecessor is $w+3^k2^gt$. If it is a
nonunit then its offset is zero, so the comparison
against $w$ can never be positive. We may therefore
include this term as zero. Formula (6) gives
$$
 R_{k+1,a}(v,t)
        =\sup_{Sw=v}\frac{3w}{3w+1}R_{k,a}(w,2^{g(w)}t).
$$
This proves (7) by induction. In particular a nominal
source divisible by three can still contribute.

## Classes and transport

The meeting relation is an equivalence relation,
since meetings persist at all later dates. The
difference $e_r(y)$ persists too. Changing the
representative multiplies the variable $t$ in $E_r$
by a fixed power of two. This preserves $m$ and the
unit condition. The map $S$ on classes is injective by
adding one step to a meeting. For surjectivity note
that $S(4r+1)=Sr$, and at least one of $r,4r+1$
is a unit. Every ordinary unit has a positive odd
predecessor.

The events are measurable, since strict inequalities
for $M$ can be tested at finite depth. For $y=r$,
the input $r+t$ can lie in any neighborhood of $-1$
in $\mathbb Z_3$ with positive probability. At $-1$
a word of $n$ gaps one is admissible and has offset
$(3/2)^n-1$. This word persists on a whole residue
class. Thus $q_C>0$. Also
$$
 \sum_Cq_C\le\sum_{y>0\ {\rm odd}}m\{M>y\}<\infty             \tag{8}
$$
by the union bound and the first moment in L13832.

Set $t'=3\cdot2^{-g(r)}t$. For $y\in C$, $w=Sy$,
$$
 e_{Sr}(w)=e_r(y)+g(r)-g(y),\qquad
 I_{g(y)}(w+2^{e_{Sr}(w)}t')=y+2^{e_r(y)}t .
$$
Thus a witness $y$ for $E_r$ gives one for $E_{Sr}$
at $t'$ by (6). Conversely, undoing one step for a
witness $w$ at $t'$ gives a positive ordinary odd
$y$ by the argument for (7). It belongs to $C$ by
injectivity on classes. Since the comparison is strict,
some gap realizes a strict inequality even when the
supremum is infinite. We have proved
$$
       E_{Sr}\cap3\mathbb Z_3=3\cdot2^{-g(r)}E_r .
$$
Taking masses proves (1).

## A common truncation for the row

Under $3^k dm(z)$ the odd representatives
$1\le v<2\cdot3^k$ have mass one each. At each $v$
the variable $t=(z-v)/3^k$ is Haar uniform. Use (7)
there. A change from zero at $a$ to a positive value at
infinite depth needs some $y$ with
$$
 M_a(y+2^{H_k(y)}t)\le y<M(y+2^{H_k(y)}t).
$$
Each $y$ belongs to only one terminal and its argument
is Haar uniform. Summing and applying L13832 (2)
gives (2). Likewise deleting every $y>Y$ in (7) changes
the value on a set of total mass at most
$$
              \sum_{y>Y}m\{M>y\}\ll Y^{-1/2},
$$
using L13832 (1) at exponent $3/2$. This is uniform
in $k,a$.

Fix $Y$. For large $k$ all $y\le Y$ under consideration
have $S^ky<2\cdot3^k$ since $Sx+1\le(3/2)(x+1)$.
Two of them have the same terminal exactly when they
belong to the same class, once $k$ is sufficiently
large. In each represented class choose a representative
$r$ from this finite list. Changing variables to
$u=2^{H_k(r)}t$ turns the maximum in (7) for the
truncated class into the maximum over $y\in C$, $y\le Y$
of
$$
     \frac{(M_a(y+2^{e_r(y)}u)-y)_+}{yF_k(y)},\qquad
 F_k(y)=\frac{2^{H_k(y)}S^ky}{3^k y}
       =\prod_{i=0}^{k-1}\left(1+\frac1{3S^iy}\right).        \tag{9}
$$
All terms in this maximum use the same $u$.

## Rates and moments

A bounded subsequence of a positive integer orbit
forces a repeated value, hence eventual periodicity.
On a cycle the log of the product in (9) divided by
$k$ tends to the stated $\lambda_C>0$ by multiplying
over a period. The same limit holds after any fixed
initial segment. For the cycle at one the rate is
$\ln(4/3)$. The odd sites of any other cycle are at
least five since they are units. Its rate is at most
$\ln(16/15)$.

On escape $F_k(y)$ tends to a finite $F(y)$. Here
are details. The shortcut trajectory visits each site
at most once. Among its sites in $[2^l,2^{l+1})$ at most
$2^{lH_2(3/5)}$ have more than $3l/5$ odd departures
in the next $l$ shortcuts, by the parity count in
[[theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_proof|L13832]].
All other sites have distinct images through $l$
shortcuts bounded by $3\cdot3^{3l/5}$, since
after $l$ steps with $s$ odd departures the value is
at most $3^s(2^{-l}x+1)$ by summing the affine terms.
Both counts have exponent below one in $2^l$. Thus
the sum of reciprocals of the sites is finite and
the log rate in (9) is zero.

For almost every $u$ each numerator in the finite list
(9) stays zero or tends increasingly to a positive
finite limit. In the latter case its logarithm divided
by $k$ tends to zero along every joint sequence.
Hence the negative log of the maximum divided by $k$
tends to $\lambda_C$ on the union of the positive
events. Elsewhere the test contributes zero. Apply
bounded convergence and then let $Y$ grow, using
(8) and the uniform mass bound above. This proves (3).
The same proof with $v=1$ omitted removes precisely
the class of one, since the finite list contains one.
This gives the second limit in (4). For the first,
approximate the indicator of rates below $c$ from
above and below by continuous functions differing
only inside the gap. Strict positivity in (1) gives
the equivalence since every positive integer reaches
an odd integer.

For (5) choose $\max(1,h)<p<2$. The cost in the
integral of omitting all $y>Y$ is at most
$$
          \sum_{y>Y}\int (M/y)^p\,dm\ll_p Y^{1-p}.
$$
Indeed a change in the maximum to the power $h$ is
bounded by the sum of the omitted $h$th powers and
only $M>y$ can contribute. On the finite list use
the same domination and (9). Every term from a cycle
component tends to zero. The resulting limit is
$$
 \sum_{C\ {\rm escaping}}\int
   \sup_{y\in C}\left(
       \frac{(M(y+2^{e_r(y)}u)-y)_+}{yF(y)}\right)^h dm(u)
$$
with any one representative $r$ per class. The tail
bound applies to this expression too. Each escaping
class contributes positively by (1), proving (5).
