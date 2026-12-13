---
name: theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_proof
desc: |
  Pass from a singular joint law to nullity of the offset
  sections. Integrate over scales at a fixed target and
  use the first tilted minima across all components.
tags: []
sources: []
created: 2026-12-13T08:34:15Z
updated: 2026-12-13T08:48:32Z
---

# theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_proof

[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|..]]

***

Use the notation of the statement. Admission at $v$
implies admission of every prefix. For positive odd $v$
the sites $x_i=(v-Y_i)/w_i$ are ordinary odd positives
with $x_0=v$ and $Sx_i=x_{i-1}$. Indeed
$x_i=(2^{a_i}x_{i-1}-1)/3$ is integral by admission,
then odd and positive by induction.

## Almost every address

Write $m$ for Haar probability on $\mathbb Z_3$. For
each $v$ take the closure $K_v$ of **all** its admitted
finite offsets, without the prefix bound. The graph
$G=\{(t,v):t\in K_v\}$ is measurable by taking distances
to the countable family of offsets with their clopen
admission conditions. For $p>1$ sufficiently close to one,
$$
 \int\sum_{\text{admitted words of length }i}w_i^p\,dm(v)
      =\left(\frac{3^{p-1}}{2^p-1}\right)^i=A^i,\qquad A<1.
$$
Each word is admitted with probability $3^{-i}$ and
the logarithmic derivative of the base at one is
$\ln(3/4)$. The sum over $i$ of the suprema of the
admitted weights at each depth is therefore in $L^p(m)$,
by the triangle inequality. It bounds the sections in
size and gives uniformly small series tails at almost
every fixed $v$.

Use product volume on the real and ternary coordinates.
Up to volume zero,
$$
 G=\bigcup_{a\ge1} F_a(G),\qquad
 F_a(t,v)=((3t+1)/2^a,(3v+1)/2^a).                            \tag{3}
$$
Prepending a gap gives inclusion in $G$. Conversely, at
an address with the tail bound take a convergent sequence
of finite offsets. A fixed first gap along a subsequence
leaves a limit in the section at $(2^a v-1)/3$ after its
removal. If the first gap tends to infinity, every fixed
initial portion tends to zero, hence so does the whole
offset. Empty words also give zero.

The volume of $G$ is finite. Each $F_a$ scales volume
by $2^{-a}$ since the ternary factor is $1/3$.
Positive volume would give disjoint images up to null
sets and a stationary probability, normalized volume
on $G$, for independent choices with weights $2^{-a}$.
Iterate the identity in law with an independent sample
of that probability at the far end. The remainder is
multiplied by $w_i$, tending to zero both in the reals
by the strong law ($H_i/i\to2$) and in the ternary
metric. This would make the stationary probability the
joint law of the two sums of the infinite offset series.
That law is singular by
[[theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_proof|L13787 §1]].
Thus almost every section is null.

## An ordinary target

For fixed $b>0$ the graph of $E_b$ is compact. The tail
bound is now uniform over **all** addresses. In a convergent
sequence of addresses and finite offsets, fix successive
gaps on subsequences. If the words end or a next gap tends
to infinity along a subsequence, the limit is the preceding
prefix. Otherwise the infinite word gives the limit.
Every fixed prefix passes the closed admission test at the
limit address. Approximating section points by finite
offsets proves the assertion, including the description
of all points by finite or infinite words.

Consequently $|E_b(v)|$ is bounded and upper semicontinuous,
as seen by covering a section by finitely many open intervals
of arbitrarily small excess length. It vanishes almost
everywhere since $E_b(v)\subset K_v$. Hence
$$
 \sum_{x\le X,\ x\text{ odd}}\frac{|E_b(x)|}{x}=o(\ln X).      \tag{4}
$$
Indeed take the supremum of the section length in each
class modulo $3^k$. For fixed $k$ the odd integers in each
class have reciprocal sum $(\ln X)/(2\cdot3^k)+O_k(1)$.
Let $k$ increase and use bounded convergence for these
upper approximations.

Fix a positive odd $v$. For a point given by an infinite
word in $E_b(v)$ put $t_i=-\log_2 w_i$ and $r_i=t_i-bi/2$.
Given $0\le s\le U$, take the last $j$ with $r_j\le s$.
It exists since $r_0=0$ and $r_i\ge bi/2$. Thus $t_j\le2U$
and for all $k\ge1$,
$$
 w_{j+k}/w_j<2^{-(s-r_j)}2^{-bk/2}.
$$
The point lies in
$$
 Y_j+w_j\big(E_{b/2}(x_j)\cap[0,C_b2^{-(s-r_j)}]\big),\qquad
 C_b=\tfrac13\sum_{k\ge1}2^{-bk/2}.
$$
Ignore the countably many finite offsets. Cover at each
$s$ by all such prefixes. Bound the intersection length
by the geometric mean of the two lengths and integrate
for each prefix over $r_j\le s\le U$. This gives
$$
 U|E_b(v)|\ll_b
  \sum_{\text{admitted prefixes with }t_j\le2U}
                   w_j\sqrt{|E_{b/2}(x_j)|}.                 \tag{5}
$$
Each $x_j\le v2^{2U}$ and $w_j\le v/x_j$. For a fixed
$x_j=x$ there is one word per visit of $x$ to $v$.
If there are repeat visits the later weights decrease
geometrically, with ratio $3^p2^{-h}<1$ for odd period
$p$ and total gap $h$. Indeed multiplying the $p$ odd
steps around the cycle gives
$2^h/3^p=\prod_z(1+1/(3z))>1$ over its odd sites.
Thus the sum of the weights at $x$ is $O_v(1/x)$.
By Cauchy–Schwarz and (4) at $b/2$, the right side of
(5) is $o_v(U)$. This proves (1).

## Passing to all components

For odd $x$ take the first minimum of $2^{i/128}T^i x$
over the entire forward path. It exists because heights
are positive integers. Its site $v=P(x)$ is odd since a
following halving improves an even minimum. Also $P(v)=v$.
In a periodic basin the minimum is attained at or before
the first visit to the least odd cycle site. Later heights
are at least that site since the halvings on the cycle
go only as low as the next odd site.

Over all components together
$$
                         \sum_{P(v)=v}1/v<\infty.             \tag{6}
$$
For all integers $2^l\le v<2^{l+1}$ let $J_i$ count odd departures
in the first $i$ shortcut steps. The length $l$ parity
lists run once over all binary words of length $l$.
Indeed changing $v$ by $2^i$ preserves the first $i$
parities and changes $T^i v$ by $3^{J_i}$, an odd
integer. For $P(v)=v$,
$$
  2^{-l/128}v\le T^l v\le3^{J_l}(v/2^l+1)
$$
by expanding the steps and bounding the additive terms
by a geometric sum. This forces $J_l>5l/8$ for large $l$
since $3^{5/8}<2^{127/128}$. The fraction of such lists
is at most $e^{-l/32}$ by the binomial tail bound.
Summing over the shells gives (6).

Reverse the path from $v=P(x)$ back to $x$. Each nonempty
prefix has $x_i>2^{H_i/128}v$, so
$w_i\le v/x_i<2^{-i/128}$. On this part of the path the
sum of $\ln(1+1/(3x_i))$ is therefore at most $B/v$
with $B=\tfrac13\sum_{i\ge1}2^{-i/128}$. Take one more
odd step from $v$ unless it is the endpoint and start
again. Its cost is at most $1/(3v)$. The successive
minima sites on a stopped path are distinct since there
is no repeat before the first arrival at the endpoint,
or anywhere on escape. Thus $-\ln q(x)$ is bounded by
the sum of $(B+1)/v$ over $P(v)=v$ in its component.
By (6) this proves the first part of (2).

Along the path $q(Sx)=q(x)(1+1/(3x))$ before the endpoint.
The values tend to one on escape and finish at one on a
finite path. Multiplying to the first minimum gives
$$
 q(x)=q(v)(1-Y_j/v)
       \in q(v)-(q(v)/v)E_{1/128}(v).                          \tag{7}
$$
This is a compact null set and $|q(x)-q(v)|\le B/v$.

For $M\ge1$ let $F_M$ be the finite union of the sets
in (7) for $P(v)=v\le M$, together with one. For
$P(v)=v>M$ take open intervals of radius $(B+1)/v$
about $q(v)$ and write $O_M$ for their union.
All phases belong to $F_M\cup O_M$, with $|O_M|\to0$
by (6).

The closure of each connected interval of $O_M$
meets $F_M$. Start at any generating center $q(v)$
in that interval. If $v$ is an endpoint then $q(v)=1$.
Otherwise the step to $q(Sv)$ has length at most $1/(3v)$
and stays inside. Either it meets $F_M$ or the center
for $P(Sv)$ belongs to the same interval by (7).
Iterate. Each new center advances at least one odd step.
A finite path ends at one in phase, and on an infinite
continuation the centers tend to one.

It follows that the boundary of $O_M$ lies in $F_M$
together with countably many interval endpoints. Indeed
distinct intervals in any accumulating sequence have
lengths tending to zero and each closure meets the
closed set $F_M$. Thus the closure in (2) has length
at most $|O_M|$. Letting $M$ increase proves (2).
