---
name: theory/models_computation/tao_power_rate/L13906_remaining_times_at_a_first_meeting
desc: |
  If two paths first meet after n odd returns at a record
  height on one simple path, the number of dates with
  unequal remaining shortcut times grows faster than
  the square root of n. A finite inequality also applies
  when the meeting is below earlier heights.
tags: []
sources: []
id: L13906
statement: |
  Use odd return S of the positive shortcut T. Let v_i,w_i
  be two S paths first equal at i=n>=1, with v_n=w_n=y.
  Choose v simple through y, always possible. Call a date
  equal if the remaining shortcut times through odd date n
  agree. Let
  D=max log_2(v_i/y) over equal dates including n. Among
  0<=i<n let M count the unequal dates and R their runs.
  Put theta=log_2 3 and b=theta-1. For each integer L>=2
  let q count equal runs of length at least L in [0,n).
  Then n<=M+(L-1)R+q+q(D+b(M-q+1)+q 2^(-L))/theta.
  Also y |v_i-w_i| <= (29/20) v_i (3/2)^M_i at each
  equal i<n, with M_i counting unequal dates in [i,n).
  Using Evertse (1984), Theorem 2, there is an absolute A
  such that for each fixed integer K>=1 some C_K gives
  n<=A(M+D)R/K+C_K(1+M+D). As n tends to infinity,
  M(M+D)/n tends to infinity. In particular D=O(sqrt n)
  forces M/sqrt n to tend to infinity.
  At first contact with a fixed escaping S path at a record
  on that path, align the last n odd returns of both paths,
  n the smaller distance to contact. As n tends to infinity,
  for each fixed 0<epsilon<1 the number of aligned pairs
  before contact with larger/smaller >=2-epsilon grows
  faster than sqrt n under the same arithmetic input.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13889]
created: 2026-12-16T06:37:51Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13906_remaining_times_at_a_first_meeting

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13906_remaining_times_at_a_first_meeting/_proof|_proof]]: Compare the differences between successive equal dates.
Group whole runs at two and use the corrections after a long run at three.

***

**At a record height, a late first meeting after the same number
of odd returns requires more than any fixed multiple of the
square root of that number of unequal remaining times.**

On positive integers put $T(2u)=u$, $T(2u+1)=3u+2$. For positive
odd $x$ put $g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$.
Use binary logarithms. Consider two paths $v_i=S^i v_0$ and
$w_i=S^i w_0$ with $v_i\ne w_i$ for $0\le i<n$ and $v_n=w_n=y$,
where $n\ge1$. Choose as $v$ a path with all $n+1$ sites distinct.
There is always such a choice.

Call a date $i$ **equal** if
$$
            \sum_{t=i}^{n-1}g(v_t)=\sum_{t=i}^{n-1}g(w_t).
$$
This compares the total number of shortcut steps left on each
path. The count in
[[theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting/_index|L13849]]
compares the individual gaps $g(v_i),g(w_i)$.

Take the maximum $D$ of $\log(v_i/y)$ over equal dates, including
$n$. Thus $D\ge0$, and $D=0$ if $y$ is a record on the simple
path. Count the unequal dates in $[0,n)$ by $M$ and their maximal
consecutive runs by $R$. Put $\theta=\log 3$, $b=\theta-1$.

## Finite bounds

For each equal date $i<n$ let $M_i$ count the unequal dates in
$[i,n)$. Then
$$
        y|v_i-w_i|\le \frac{29}{20} v_i(3/2)^{M_i}.              \tag{1}
$$
For each integer $L\ge2$, let $q$ count the maximal runs of equal
dates of length at least $L$ in $[0,n)$. Then
$$
 n\le M+(L-1)R+q+
      \frac q\theta\left(D+b(M-q+1)+q\,2^{-L}\right).            \tag{2}
$$
In particular at $D=0$,
$$
             n\le\frac b{4\theta}M^2+O(M\log(2+M)).
$$
These bounds use the
[[theory/g0_cycles/L13889_distinct_odd_product/_index|product bound for distinct odd departures in L13889]],
including its integer checks.

## Arbitrary first meetings

Use also
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2 (14)]]
with positive constant. For an absolute $A$ and every fixed
integer $K\ge1$ there is a $C_K$ such that
$$
               n\le A(M+D)R/K+C_K(1+M+D).                      \tag{3}
$$
Along any sequence with $n\to\infty$,
$$
                 \frac{M(M+D)}n\longrightarrow\infty.          \tag{4}
$$
Thus $D=O(\sqrt n)$ implies $M/\sqrt n\to\infty$.
When $M+D=o(n)$, (3) gives even $(M+D)R/n\to\infty$.
The proof gives no effective threshold for (4).

For example, fix an odd path escaping to infinity and take
another odd path up to its first visit to any site of the fixed
one. Align the last $n$ returns of each, where $n$ is the smaller
of the two odd distances to that site. If $n\to\infty$ and the
site is a record on the fixed path, then for each fixed
$0<\epsilon<1$ the number of aligned pairs with larger divided
by smaller at least $2-\epsilon$ grows faster than $\sqrt n$.
A late contact alone need not give long aligned paths.

## Roadmap

The bounds allow many unequal dates. They do not exclude escape
or require that a second path approach a particular high site.
