---
name: theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths/_proof
desc: |
  Compare infeasible odd optima after deleting a prefix. On
  escape, locate a later minimum with large shortcut label.
  A duration bound on the intervening interval gives both counts.
tags: []
sources: []
created: 2026-12-25T02:32:09Z
updated: 2026-12-25T04:53:26Z
---

# theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths/_proof

***

Use the maps, levels and counts of
[[theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths/_index|L15101]].

## The two bounds on a finite path

By [[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
each $z_b$ exists and is unique. The optimal scores strictly
increase with $b$. Each unit $u$ admits a unit predecessor,
and prepending it multiplies the score by a factor greater than
one. Choose $g=1$ or $2$ making $v=(2^g u-1)/3$ integral.
If $3\mid v$, use $4v+1$ instead, with gap $g+2$.

Given a candidate $x$ of count $b$, strip all leading halvings.
The resulting unit has the same score and reaches $y$ after
$b$ odd returns. If $h_b\le N$, doubling $z_b$ exactly $N-h_b$
times realizes the best score at that count, uniquely.

Suppose instead $h_b=N+l$ with $l>0$. Comparing the candidate
with $z_b$ gives $z_b\le2^l x$. Oddness makes this strict.
Write $z_b=2^l x-d$ with $d>0$. On all integers the same
shortcut formulas take negatives to negatives. The first
$l$ parities of $z_b$ and $-d$ agree, since each shortcut
loses at most one power of two from their difference. With
$j=J_l(z_b)\ge1$ we get
$$
 u=T^l z_b=3^j x+T^l(-d)<3^j x.
$$
The positive integer $u$ is prime to three, as this property
persists under $T$. Its remaining path has length $N$ and
count $b-j$, with score strictly larger than the candidate's
since $3^{b-j}u<3^b x$. Thus no candidate of count $b$ can
maximize when $h_b>N$. There are only finitely many candidates since
each site has at most two shortcut predecessors. Count zero is
feasible, so strict increase gives the stated winner.

L14166 gives $2h_b\le5b+12$. If $5b+12\le2N+1$ then $h_b\le N$
by integrality, proving (1). For even $m\ge8$ take $N=5m/2+5$
and choose a unit target in the equality class at depth $m$
in that theorem. Then $h_m=N+1$ but $h_{m-1}\le N$.
The winning count $m-1$ attains (1).

For $m=N$ take $b=\lfloor(2N-10)/5\rfloor$. We may suppose
$b>0$ and $h_b>N$, so $2h_b=5b+12=2N+2$.
The equality analysis following
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|L14166, proof (4)]]
puts this depth in state $M$ with $b\ge8$. In particular $b+2\le N$.
If $h_{b+1}<h_b$ we are done. Otherwise the table permits only
the change $+2$ from $M$ to the state called $N$ there. That
state has no direct continuation. The proof of (4) excludes
both $-1$ and $-2$ from it. Thus $h_{b+2}\le h_b+2-3\le N$.

## Comparing labels on an escaping component

By [[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|the level construction in L13828]],
$B_i=2^{k_i}w_i/3^i$ increases to the same finite positive
limit $L$ as the phases along any orbit. Every level has units
and every label at level $i$ is at most $\theta i+\log_2 L$
because the unit is at least one. Hence $K_i$ exists, and
$K_i\ge t_i\ge i$ for $i\ge0$.

Comparison with $Sw_s$ gives
$B_{s+1}-B_s\le 2^{k_s}3^{-s-1}$. A unit of label $K_j$
has phase at least $B_j$, and its first increase in phase
is $2^{K_j}3^{-j-1}$. It follows that
$$
 2^{K_j-\theta j}\le 3(L-B_j)
       \le\sum_{s\ge j}2^{k_s-\theta s}.                        \tag{5}
$$
If $\limsup k_s/s<\Lambda$, choose $\alpha$ strictly between
them. The right side is then $O(2^{(\alpha-\theta)j})$ by
geometric summation. This forces $\Lambda\le\alpha$, impossible.
The reverse bound follows from $k_s\le K_s$.

For both counts there is a constant independent of $n$ with
$$
                  p k_n+q n\le r C_n+O(1).                    \tag{6}
$$
For all direct steps apply
[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof|L14189, proof (8)]]
starting at zero. For record steps use
[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_proof|L13829, proof (6)]]
between the last record $b$ at or before zero and the last
record $l$ at or before $n$. The inequality gives
$7(k_l-k_b)\le6(l-b)+24C_n+O_b(1)$, since only a fixed
initial interval can add steps to the count. Now $k_n\le k_l$
and $l\le n$. This proves (6), and taking upper limits gives (2).

We will also need, for any $i<t$,
$$
                 k_t-k_i\le(5/2)(t-i)+5.                      \tag{7}
$$
Choose a common future target at least one odd return after both
$w_i$ and $w_t$. Their depths to it are $a+t-i$ and $a$ for
some $a\ge1$. Each realizes the optimal score at its depth,
since a better path would start at a smaller phase on the same
level. The duration difference is $k_t-k_i$. At this target
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|L14166, proof (4)]]
gives $2(h_{b+1}-h_b)-5\le P_b-P_{b+1}$ for $b\ge1$, with
$0\le P_b\le10$. Summing from $a$ through $a+t-i-1$ proves (7).

## From a later large label to a prefix count

Suppose $\Lambda<\theta$. For each $j\ge1$ some $d\ge0$ satisfies
$$
       k_{j+d}\ge K_j+\theta d-\log_2((d+1)(d+2)).             \tag{8}
$$
Otherwise (5) fails, since $1/((d+1)(d+2))$ sums to one.
Fix such a $d=d(j)$ and put $t=j+d$. Using
$k_t\le(\Lambda+\epsilon)t$ for fixed $0<\epsilon<\theta-\Lambda$
and all large $j$ gives $d=O(j)$ by absorbing the logarithm.
Now $k_t\le\Lambda t+o(j)$ gives
$$
       d\le\frac{\Lambda j-K_j}{\theta-\Lambda}+o(j)
        \le Rj+o(j).                                           \tag{9}
$$
In particular along any subsequence with $K_j/j\to\Lambda$
we have $d=o(j)$. By (7) and (8) this implies
$k_j/j\to\Lambda$ along that same subsequence.

Fix $1\le j\le n$. If $t\le n$, use monotonicity of the count,
(6) at $t$ and (8). Since $p\theta+q>0$ in both cases,
$$
 r C_n\ge p K_j+qj+(p\theta+q)d-O(\log(2+j))
        \ge pK_j+qj-O(\log(2+j)).
$$
If $t>n$, use (6) at $n$, then (7) and (8), obtaining
$$
 r C_n\ge pK_j+qj+(5p/2+q)(n-j)
                -p(5/2-\theta)d-O(\log(2+j)).
$$
With $[u]_+=\max(u,0)$ these imply
$$
 r C_n\ge pK_j+qj-
 \left[p(5/2-\theta)\frac{\Lambda j-K_j}{\theta-\Lambda}
                   -(5p/2+q)(n-j)\right]_+-o(n).
$$
The error is uniform for $1\le j\le n$ because the maximum
through $n$ of a fixed $o(j)$ error in absolute value is $o(n)$.
Take $j=\lfloor n/(1+cR)\rfloor$. Then (9) and $5p/2+q>0$
make the positive part $o(n)$, since $K_j\ge\lambda j-o(j)$.
Dividing by $rn$ yields (3).

## The shortcut clock

After a fixed number of initial shortcuts, any given path in
the component follows the reference ray. Its count $J=J_N(x)$
tends to infinity. The first odd site at or after date $N$
has level $J+O_x(1)$ and label at least $N-O_x(1)$ by the
label increments. Therefore
$$
 N-O_x(1)\le K_{J+O_x(1)}\le(\Lambda+o(1))J .
$$
Multiplying the shortcut inequalities gives
$T^N x\ge 3^J 2^{-N}x$, hence (4). If $\Lambda<\theta$,
this lower speed is positive. Under the stated Subspace
Theorem input the single-step case of
[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_index|L14546 (1)]]
then gives $\limsup b(l)/l>8.723411$ on every such path.
This proves the final implication.
