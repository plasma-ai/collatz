---
name: theory/models_computation/tao_power_rate/L13835_depth_of_large_ternary_residuals/_proof
desc: |
  Compare the stopped inverse words by their
  total mass. Use the log drift to locate the
  stop and a finite grid to bound the remaining
  depth. Compare pairs at a fixed meeting date
  before removing the ordinary cutoff.
tags: []
sources: []
created: 2026-12-13T11:38:29Z
updated: 2026-12-13T11:38:29Z
---

# theory/models_computation/tao_power_rate/L13835_depth_of_large_ternary_residuals/_proof

[[theory/models_computation/tao_power_rate/L13835_depth_of_large_ternary_residuals/_index|..]]

***

## One stop for all witnesses

Write $p(Y)=m\{M>Y\}$ and $p_a(Y)=m\{M_a>Y\}$.
Choose independent inverse gaps under $Q(g)=3\cdot4^{-g}$.
Use $w$ for the forward word corresponding to an initial
segment of these choices. Write $\phi_w(x)=A_w+L_w x$
for its affine map and $n$ for its length. Its probability
is $Q(w)=3^{-n}L_w^2$ and its current inverse state is
$u=(Y-A_w)/L_w$. The log multiplier has positive mean
step $\mu$, so the stop at $B$ occurs almost surely.
Every witness also reaches this stop since its final
inverse state is negative.

On a stopped word define $D=Y/(L_w u)\ge1$.
By [[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_proof|L13834 (5)]]
the stopped words satisfy
$$
 1\le\sum_w Q(w)D^2=Y^2\sum_w3^{-n}u^{-2}
                       \le (1+6/B)^2.                         \tag{2}
$$
Indeed $B/2\le u\le B$ and the bound there uses
$(u+3)^{-2}$.

Having some witness through this stopped word
means precisely that $z\in\phi_w\{M>u\}$. The
remaining offset must exceed $u>0$, so that its
terminal is a unit. Conversely one can prepend any
such remaining word. The conditional mass is therefore
$$
          3^{-n}p(u)/p(Y)=(1+o(1))Q(w)D^2,                    \tag{3}
$$
uniformly by L13834 (1) at $u,Y\ge B/2$. By (2) the
sum of these masses is $1+o(1)$ and their union has
conditional probability one. Thus the expected number
of qualifying stopped words in excess of one is $o(1)$.
A measurable selection, for example the first witness
in a fixed enumeration, loses only this total mass.
By (2) and $D\ge1$ the masses in (3) also differ from
$Q(w)$ by $o(1)$ in sum of absolute values. This proves
the comparison of histories.

## The depth of the crossing

Let $N$ be the stopping length under $Q$, and let
$R_j$ be the log of the multiplier after $j$ choices,
$R_0=0$. For fixed $B\ge45$ the following hold:
$$
 \begin{split}
 \max_{0\le j\le a}R_j\ge\ln Y-\ln B
           &\ \Longrightarrow\ N\le a,\\
 N\le a&\ \Longrightarrow\
 \max_{0\le j\le a}R_j\ge\ln Y-\ln B-\ln D .
 \end{split}                                                   \tag{4}
$$
The first follows from $A_w\ge0$. The second uses
$R_N=\ln Y-\ln u-\ln D$. By (2), $\ln D$ is bounded
in probability uniformly in $Y$. Also $\max_{j\le a}R_j-R_a$
has the law of $\max_{j\le a}(-R_j)$ by reversal and
is bounded in probability by positive drift. Under
$Q$ the gap variance is $4/9$. By the central limit
theorem and (4), $Q(N\le a)\to\Phi(-s)$. This holds
also with $a$ replaced by $a-l$ for any fixed $l$,
including when $s$ is infinite, by tightness of the
standardized sums.

A witness by depth $a$ requires a stopped word of
length at most $a$. Conversely, for a stopped word
with $n\le a-l$ we may require the remaining witness
by depth $l$. The conditional probability lost for
this word is at most $3^{-n}(p(u)-p_l(u))/p(Y)$.
For every $\epsilon>0$ and all sufficiently large
fixed $B$ there is a finite $l=l(B,\epsilon)$ with
$$
     p_l(u)\ge(1-\epsilon)p(u)\qquad(B/2\le u\le B).
$$
To see this, take a finite increasing grid covering
the interval with successive ratios at most $1+\eta$,
including the endpoints. L13834 (1) gives ratios of
successive tail probabilities at least $1-\epsilon/2$
for small $\eta$ and then large $B$. At each grid
point $p_l$ increases to $p$. Compare $p_l$ at the
right endpoint of each subinterval with $p$ at the
left endpoint.

Since $M_a$ increases with $a$ by
[[theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_index|L13832]],
existence by depth $a$ is equivalent to $M_a>Y$.
The selection bound and (3) now give
$$
 Q(N\le a-l)-\epsilon(1+o_B(1))-o_B(1)
 \ \le\ p_a(Y)/p(Y)\ \le\ Q(N\le a)+o_B(1).
$$
Here the errors tend to zero as $B$ increases,
uniformly in $Y>B$. Take the stated limit with
$B,l$ fixed, then increase $B$ and decrease
$\epsilon$. This proves the first line of (1).

## The row of odd representatives

Under $3^k\,dm(z)$ each representative $v$ has
mass one, with $t=(z-v)/3^k$ Haar uniform. Write
$H_k(y)=\sum_{0\le i<k}g(S^iy)$. By
[[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_proof|L13833 (7) and (9)]]
the event $X_{k,a}>Y$ on that row is the union over
all positive odd $y$ with $S^ky=v$ of
$$
     M_a(y+2^{H_k(y)}t)>y(1+YF_k(y)).                          \tag{5}
$$
An odd multiple of three is allowed for $y$. The
shifted argument on the left must be a unit. Each
$y$ occurs at most once and each fixed $y$ eventually
occurs, since $Sx+1\le(3/2)(x+1)$.

By L13834 (1) the mass for $y$, multiplied by $Y^2$,
is $O(y^{-2})$. If $y$ enters a cycle then $F_k(y)$
tends to infinity and its scaled mass vanishes by
the same estimate. On escape $F(y)$ is finite, by
the reciprocal sum on escaping paths in the proof
of L13833. For fixed such $y$ the log threshold in
(5) differs from $\ln Y$ by a bounded amount. The
first line of (1) gives the limit of the scaled mass
as $C\Phi(-s)/(y F(y))^2$.

It remains to bound the double counts on a fixed
finite list. If distinct $y,y'$ ever have the same
terminal at equal depth, fix such a depth $j$ and
write $b=S^jy=S^jy'$. At any $k\ge j$, multiplication
of $t$ by $2^{H_{k-j}(b)}$ preserves its Haar law.
Thus the joint probability in (5) is bounded above by
$$
 m\{t:M(y+2^{H_j(y)}t)>Y,\ M(y'+2^{H_j(y')}t)>Y\}.
$$
At $z=b+3^j t$ these arguments are the inverses
under the two actual $j$-gap words. The words are
distinct by injectivity of a fixed affine map.
Where either maximum is positive its corresponding
inverse is a unit. Thus the smaller of the two
squared maxima is integrable in $t$ by L13834 (2),
since the two slopes are fixed and the law of $z$
has bounded density $3^j$ on its cylinder. The last
display is $o(Y^{-2})$ by the tail bound for an
integrable square. Pairs never meeting use disjoint
representatives.

This proves additivity in the limit on every finite
list. The uniform bound $O(y^{-2})$ removes the
truncation and proves the second line of (1).
