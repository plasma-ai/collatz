---
name: theory/g2_divergence/L14402_factor_counts_and_initial_height/_proof
desc: |
  Partition any interval by first occurrences and apply
  the height estimate for repeated summands. Count the
  components of the limiting height that reach the test
  length and the time used between them.
tags: []
sources: []
created: 2026-12-23T03:37:38Z
updated: 2026-12-23T03:37:38Z
---

# theory/g2_divergence/L14402_factor_counts_and_initial_height/_proof

***

For [[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402]]
write $x_i=T^ix$, $h_i=\log_2 x_i$, $J_i$ for the number of
odd inputs before $i$ and $p=p_w(m)$. We give the proof for
arbitrary segments, including the conversion to a one-length
test. The final site $x_n$ is allowed to repeat.

## First occurrences

Assume some factor of length $m$ repeats. For $1\le q\le m/2$
cut $w$ into consecutive pieces of length $q$, allowing a
shorter last one. Choose the first occurrence in $w$ of each
piece. For any $s$ with an earlier occurrence of $w[s,s+m)$
the chosen intervals avoid
$$
                        [s+q-1,s+m-q+1).
$$
Indeed a piece meeting this middle part must lie wholly in
$[s,s+m)$ and so has an earlier occurrence. This applies
even when the copies overlap. The $n-m+1-p$ excluded intervals
have distinct integer left endpoints and length $m-2q+2$.
Their union therefore contains at least $n-p-2q+2$ letters.

Cut the union of the chosen intervals at all their endpoints
and copy the subdivisions back to the original pieces. The
sum $D$ of the lengths of distinct resulting words, counting
each just once, is at most $p+2q-2$. There are $O((n/q)^2)$
pieces since we cut $O(n/q)$ intervals at $O(n/q)$ endpoints.
To restrict to any subinterval, cut at its left endpoint and
split all copies of the affected word at the same offset.
This at most doubles the piece count and does not increase
$D$. Repeat at the right endpoint and discard the outside.

## Intervals at large height

Continue to assume that some factor of length $m$ repeats.
For any $0\le l\le r\le n$ with $h_i\ge\delta n$ on
$l\le i\le r$ for fixed $\delta>0$, we claim
$$
                        r-l\le h_l+\theta p+o(n).
$$
We may assume $h_l\le n$ and $l<r$. Fix $0<\xi<\alpha/2$ and
use the partition with $q=\lfloor\xi n\rfloor$ on $[l,r)$.
The number of pieces is bounded in terms of $\xi$ alone.

Put $B_i=2^{i-l}3^{J_l-J_i}$. For a piece $W$ at position
$i$ of length $d$ with $v$ ones, the affine formula gives
$$
       B_{i+d}x_{i+d}-B_ix_i=B_i z_W,\qquad
       z_W=N(W)/3^v,\qquad
       0\le N(W)\le\sum_{j=0}^{d-1}2^j3^{d-1-j}=3^d-2^d.
$$
Here $N(W)$ is the constant numerator of the iterate with
denominator $2^d$. Use one generator for each distinct word
and omit zero generators. Each generator has logarithmic
height at most $\theta d$ and the multiples telescope to
$B_rx_r-x_l$. On this interval
$$
 B_jx_j=x_l\prod_{\substack{l\le i<j\\ x_i\ {\rm odd}}}
          (1+1/(3x_i))=x_l(1+O(n2^{-\delta n})).
$$
Thus each multiple is at most $x_l2^{-\delta n/2}$ for large
$n$. The heights of the multipliers and generators are $O(n)$.

Apply `prop_repeated_summands` in
`paper/parts/p07_machinery/separation_lemmas.tex` to the
starting value $x_l$, output $x_r$, time $r-l$, odd count
$J_r-J_l$ and these generators with their multiples. The
multipliers are units away from two and three. The generators
have denominators supported on three. For $z\ne0$ the quantity
$\log_2^+(|z|\,|z|_2\,|z|_3)$ is bounded by its logarithmic
height, by removing powers of two and three from the numerator
and denominator. The proposition counts each generator once,
giving $r-l\le h_l+\theta D+o(n)$. If the sum is empty,
$2^{r-l}$ divides $x_l$, giving the bound directly. The numbers
of terms and generators and their incidence can be fixed on a
further subsequence of any subsequence. This holds for each
fixed $\xi$, so $D\le p+2\xi n$ proves the claim by letting
$\xi$ decrease to zero.

## The limiting height

Take a subsequence attaining $P$. Since there are $n-m+1$
possible starts, $P\le1-\alpha$. In case of strict inequality
there is a repeated length-$m$ factor for all large $n$.
Interpolate the values $f_n(i/n)=n^{-1}\log_2(x_i+1)$ for
$0\le i\le n$ linearly. The slopes are in $[-1,a]$ since
$1/2\le (Tz+1)/(z+1)\le3/2$. A further subsequence converges
uniformly to a nonnegative function $f$ with the same bounds
on secant slopes and $f(0)\le b$.

The subset of $[0,1-\alpha]$ where $f<\alpha$ has length at
most $P$. On each finite union of closed subintervals of it
avoiding $1-\alpha$, the mesh inputs lie below $2^m$ and the
factors fit for all large $n$. The factor determines the input
modulo $2^m$, by `lemma_parity_bijection`. Distinctness thus gives
at most $p$ such mesh points. Divide by $n$ and exhaust the open
set up to endpoints.

For any component of $\{f>0\}$ with left endpoint $s$, its
length is at most $f(s)+\theta P$. Indeed round any compact
interior interval $[v,w']$ inwards to the mesh. There all
heights are at least $\delta n$ for some $\delta>0$ for all
large $n$. The high interval bound gives $w'-v\le f(v)+\theta P$.
Approach the two endpoints. Only the component containing zero
can contribute a positive $f(s)$.

Mark the times $t\in[0,1-\alpha]$ where $f(t)\ge\alpha$.
The marked set has length at least $1-\alpha-P>0$. Between
marks in distinct components the function must fall to zero
and then climb to height $\alpha$, taking at least
$\alpha+\alpha/a$ units of time. Only finitely many components
contain marks, say $j$. Their total length is at most
$b+j\theta P$. In the first the ascent before its first mark
takes at least $(\alpha-b)_+/a$. Each of the $j-1$ transitions
between components uses at least $\alpha+\alpha/a$ inside
the two components, even if a zero interval intervenes.
These portions are low except for endpoints, so
$$
           P\ge g_j=((\alpha-b)_++(j-1)\theta\alpha)/a .
$$
In the last marked component there are at least $\alpha$ units
of unmarked time after its last mark. It takes that long either
to reach zero or to reach the end. Hence
$1-\alpha-P\le b+j\theta P-g_j-\alpha$, proving the second bound.

## The one-length consequence

Suppose $P\le c\alpha$. When $P=1-\alpha$ use $C(c)\ge1+c$.
Otherwise $P\ge g_j$ forces $j-1\le ca/\theta$. The other
inequality gives
$$
  1\le b+\left((1+\theta)c+(j-1)
                  (\theta c-\theta/a)\right)\alpha
    \le b+C(c)\alpha.
$$
For fixed $c''>c'+C(c)$, if failures occur for arbitrarily large
$m$, retain the first $\lceil c''m\rceil$ inputs of each.
Their factor count cannot increase. Now $\alpha=1/c''$ and
$b=c'/c''$ would give $1\le(c'+C(c))/c''<1$. At $c=1$
we have $C(1)=1+\theta$, giving the example.
