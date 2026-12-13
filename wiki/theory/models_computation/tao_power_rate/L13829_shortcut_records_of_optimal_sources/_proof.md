---
name: theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_proof
desc: |
  A comparison with the last phase minimum below a
  site controls both labels. Count the strict losses
  over runs of skips and compare the sum with the
  accumulated corrections on a fixed escaping path.
tags: []
sources: []
created: 2026-12-13T09:27:47Z
updated: 2026-12-13T09:27:47Z
---

# theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_proof

[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_index|..]]

***

Use the labels and strictly increasing attained minima
$B_j=Q(x_j)$ of
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828]].
A unit always means a lifted unit here.

## Comparing both labels

At adjacent levels, comparison with $Sx_j$ gives
$$
             3x_j<2^{h_{j+1}-h_j}x_{j+1}\le3x_j+1.            \tag{3}
$$
If the label difference is nonnegative, integrality
forces equality at the right. Hence $x_{j+1}=Sx_j$
and the difference is $g(x_j)$. In that case $x_j$
must be the smallest unit predecessor of its image.
Indeed a smaller predecessor gives a larger reward
$1+1/(3x)$ and thus a smaller phase at the same level.
The table in L13828 gives $g(x_j)\le4$. When this gap
is at least three, $(x_j-1)/4$ is an odd predecessor
of the same image and cannot be a unit. Thus
$$
              x_j\equiv1\bmod3,\qquad x_j\equiv5\bmod8.        \tag{4}
$$

No $x_j$ is three modulo sixteen. Indeed for
$x=16u+3$ put $p=8u+1$ and $Dz=4z+1$. Then
$g(p)=2$, $g(x)=1$, $Sx=D(Sp)$, $S(Dz)=Sz$ and
$g(Dz)=g(z)+2$. The sources $p,x,Dp$ reach the same
site in two returns, with shortcut counts respectively
$H,H+1,H+2$ for some $H$. At least one of $p,Dp$ is
a unit. Both $p$ and $Dp/4=p+1/4$ are below
$x/2=p+1/2$, so a unit beats $x$ on the same level.

For any unit $v$ with labels $(j,h)$ choose the last
$i$ with $B_i\le Q(v)$. It exists and $i\ge j$ because
the positive limit of the minima exceeds every site
phase on escape, and the minima grow without bound
in the periodic case. Equality forces $x_i=v$ with
the same labels. Otherwise
$$
 B_i<Q(v)<B_{i+1}\le Q(Sx_i),\qquad
         0<3^{i-j}v-2^{h_i-h}x_i<2^{h_i-h}/3 .
$$
If $h_i-h\le0$ division by $2^{h_i-h}$ gives a positive
integer below $1/3$. A difference of one would give a
positive integer below $2/3$. Thus $h_i\ge h+2$ in
the strict case. In particular the $h_i$ are unbounded
above, by following any forward path. At the other end
$h_i\to-\infty$ by $2^{h_i}\le3^i B_i$. This gives
the records in both directions.

## The short skips

Suppose $i,i+k$ are consecutive records, $k>1$.
Set $x=x_i$, $l_t=h_{i+t}-h_i$ and $\ell=l_k$.
The first step has $l_1<0$ by (3). The last step
is a true edge with gap at most four, so $\ell\le4$.
Apply the preceding comparison to $Sx$. Its shortcut
label exceeds $h_i$, so the last minimum at or below
its phase must have index at least $i+k$. Equality
of $B_{i+k}$ with $Q(Sx)$ would force the same level,
which is impossible. Therefore for $1\le t\le k$,
$$
     B_i<B_{i+t}\le B_{i+k}<Q(Sx),\qquad
     0<2^{l_t}x_{i+t}-3^t x<3^{t-1}.                          \tag{5}
$$

For $k=2$ the discrepancy at the end is a positive
odd integer less than three. Thus $2^\ell x_{i+2}=9x+1$.
Writing $l_1=-d$ gives
$3x_{i+1}+1=2^d(9x+1)$ by the last edge. Reduction
modulo three forces $d$ even. Hence $d=2$ and $\ell\le2$
since $d+\ell\le4$. For $\ell=2$, oddness of $x_{i+2}$
requires $x\equiv3\bmod8$, hence $x\equiv11\bmod16$
by the exclusion above. The endpoint is then one modulo
four and cannot start another such skip.

For $k=3$ suppose $\ell\ge3$. Then $l_2$ is zero or
minus one. In the first case (5) gives $x_{i+2}=9x+2$,
contrary to (4) on the last edge. In the second case
$x_{i+2}=18x+d$ with $d$ odd and $0<d<6$. By (4) only
$d=1$ is possible. But $18x+1$ is three or seven modulo
eight, again impossible.

For $k=4$ suppose $\ell=4$. Then $l_3=0$ and
$x_{i+3}=27x+d$ for even $0<d<9$ with $d\equiv1\bmod3$
by (4) and (5). Thus $d=4$ and $16x_{i+4}=81x+13$.
This forces $x\equiv3\bmod16$, already excluded.

These bounds give $\ell\le k$ on every skip and
equality only in the stated case. From (5) the growth
factor is strictly greater than $3^k/2^\ell\ge9/4$.
This proves (1).

## Counting direct transitions

On a run of skips let $K=\sum k$ and $A=\sum(k-\ell)$.
At most $A+1$ equality skips occur since two cannot be
consecutive. All others obey $k\le5(k-\ell)$ since
$\ell\le4$. Hence $K\le7A+2$ and the total increase
of the second label is at most $(6K+2)/7$.

In any interval between records spanning $N$ odd levels
and containing $J$ direct transitions there are at most
$J+1$ runs of skips. Each direct transition adds at most
four to the second label. Consequently
$$
                  7\Delta h\le6N+24J+2.                       \tag{6}
$$
On a cycle take arbitrarily many periods. The shortcut
count per odd level exceeds $\theta=\log_2 3$ by the
positive reward around the cycle. This proves the strict
periodic bound.

On escape for $i<b$ a record we have
$h_i\le\theta i+\log_2 B_b$, so $h_b-h_i\ge\theta(b-i)-O_b(1)$.
Take the last record at or before $b-N$. Going back to
that record adds at most one direct transition to the
count, and the enlarged span is at least $N$. This
proves the first bound of (2).

For the second, let $r_t$ be the reference path on escape
and write $H_t=h(r_t)$. Both $B_t$ and $Q(r_t)$ tend to
the same finite limit. Since $B_j\le Q(r_j)$, comparing
the sums of their future increments by (3) yields
$$
        \sum_{t\ge j}2^{h_t}3^{-t}
             \ \ge\ \sum_{t\ge j}2^{H_t}3^{-t}.
$$
Indeed $B_{t+1}-B_t\le 2^{h_t}3^{-t-1}$ and the
increment at $r_t$ is $2^{H_t}3^{-t-1}$. A bound
$h_t\le\alpha t+O(1)$ with $0<\alpha<1$ would make
the left side $O((2^\alpha/3)^j)$ while the first
term on the right is at least $(2/3)^j$ for $j\ge0$
with the reference origin at zero. If the second
bound of (2) failed, (6) would give such an upper
bound at all sufficiently late records. Between records
the label is at most the preceding record label. This
contradiction proves (2).
