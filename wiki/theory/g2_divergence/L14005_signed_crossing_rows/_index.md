---
name: theory/g2_divergence/L14005_signed_crossing_rows
desc: |
  One more ternary digit bounds the contribution of short
  suffixes at every height. Binary digits control longer
  suffixes outside a sparse set of height exponents.
tags: []
sources:
  - "N. M. Korobov, On the distribution of digits in periodic fractions, Matematicheskii Sbornik 89(131) (1972), 654-670, Theorem 4, p. 666 (English translation: Mathematics of the USSR-Sbornik 18 (1972), 659-676, pp. 671-672). See the library card korobov_1972_sbornik."
id: L14005
statement: |
  Use the positive shortcut T and binary logs. Put theta=log 3,
  beta=theta-1, c0=1/(4 log(2/(2-theta))). At an odd nonperiodic
  y split Q_a(y)=sum_{T^a v=y} 1/v at the first minimum of
  2^(i/128) T^i v. Group by cut site, d steps from y, and take
  absolute differences of the group weights at a+1 and a.
  For any 0<b<c0/beta, including 3/16, the part with
  d<=b log^2(a+2), summed over a>=A and y>=2^n with
  0<3^K-2^a y<=2^a/3 for some integer K, is
  O_b(2^(-n-c log^2(A+2))) for some c>0. The same holds
  at one arbitrary y>=2^n with no test. For the strict
  arrival rows of L14003 the absolute variation tail from
  m is O(2^(-u log^2(m+2))) for every 0<u<c0.
  For N=2^M, outside o(N) integers n in [N,2N), all cuts
  through a<=2^(-21) M^(3/2)/sqrt(log M) cost o(n 2^(-n))
  in the crossing sum. The same holds at one arbitrary y>=2^n
  testing |theta K-a-log y|<=2^(-n). Both bounds extend
  through a<=N^(1/64) for the two ranges of maxima in (4).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13814, L14003]
created: 2026-12-16T15:41:14Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14005_signed_crossing_rows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14005_signed_crossing_rows/_proof|_proof]]: Iterate the conditional digit estimate down to
bounded length. Locate a segment with many odd
steps when an inverse sum is large.

***

**The short suffix bound holds at every height. The longer
ranges use one set of height exponents for all targets.**

## Rows and cuts

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and
binary logarithms. Write
$$
 \theta=\log 3,\quad \beta=\theta-1,\quad
 D_0=2/(2-\theta),\qquad c_0=1/(4\log D_0).
$$
Take $y$ odd and nonperiodic, so $T^j y\ne y$ for $j>0$.
Let $Q_a(y)=\sum_{T^a v=y}1/v$. In each path to $y$ cut at
the first minimum of $2^{i/128}T^i v$ through the endpoint.
The cut site $z$ is odd. Let $E_y$ be the possible cut sites
over all durations, with $d=d(z,y)$ the unique length from
$z$ to $y$. In particular $y\in E_y$ with $d=0$.

For any odd nonperiodic $z$, $G_{z,j}$ sums $z/v$ on
$T^j v=z$ with $T^i v>2^{(j-i)/128}z$ for $0\le i<j$.
Use zero at negative indices and $\Delta G_{z,j}=G_{z,j}-G_{z,j-1}$.
By [[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, Sections 1 and 2]],
$$
 Q_{a+1}(y)-Q_a(y)=\sum_{z\in E_y}\frac{\Delta G_{z,a+1-d}}z.
$$
For a condition $P$ on the cut, let $W_P(a,y)$ be the sum of
the absolute values of these terms satisfying $P$. This includes
the new cut at $d=a+1$ when allowed by $P$.

## Uniform estimates

For each fixed $0<b<c_0/\beta$, in particular $b=3/16$, take
$P$ to be $d\le b(\log(a+2))^2$. For integers $A,n\ge0$
and some $c=c(b)>0$,
$$
 \sum_{a\ge A}\sum_{\substack{y\ge2^n\\\text{crossing}}} W_P(a,y)
 +\sup_{y\ge 2^n}\sum_{a\ge A} W_P(a,y)
 \ll_b 2^{-n-c(\log(A+2))^2}.                                    \tag{1}
$$
Here and below a crossing means $0<3^K-2^a y\le2^a/3$
for some integer $K$. Every sum or supremum involving $W_P$
uses odd nonperiodic $y$. The second term of (1) has no
crossing condition. For any fixed $0<u<c_0$,
$$
 \sup_z\sum_{j\ge m}|\Delta G_{z,j}|
       \ll_u 2^{-u(\log(m+2))^2}\qquad(m\ge0).                    \tag{2}
$$

## Estimates on a set of density one

Let $N=2^M$ with integer $M$ tending to infinity. For
$n\in[N,2N)$ consider the cost
$$
 \sum_{0\le a\le A}\sum_{\substack{y\ge2^n\\\text{crossing}}} W_P(a,y)
 +\sup_{y\ge2^n}\sum_{\substack{0\le a\le A\\\text{aligned}}} W_P(a,y).
$$
Alignment means $|\theta K-a-\log y|\le2^{-n}$ for some integer $K$.
Only the first term sums over targets.

With **all cuts** and $A=\lfloor2^{-21}M^{3/2}/\sqrt{\log M}\rfloor$,
$$
        \text{cost}=O(2^{-n}M^{1210})\quad
        \text{outside }O(N M^{-80})\text{ integers }n.             \tag{3}
$$

With $A=\lfloor N^{1/64}\rfloor$, restrict the cuts as follows.
Count the odd departures $s_i$ in the first $i$ steps from $z$.
Take the first maximizer $h$ of $i-\theta s_i$ on $0\le i\le d$.
The cost is $O(2^{-n}N^{3/5})$ outside $O(N^{1-1/200})$
integers $n$ for the union
$$
       a-d+h\le M/5\qquad\text{or}\qquad d-h\le\lfloor3M/4\rfloor .
                                                                    \tag{4}
$$

Both estimates are $o(n2^{-n})$ on their common set of exponents
of natural density one. Only (3) uses
[[../library/korobov_1972_sbornik/theorem_4|Korobov, Theorem 4]].

At offset zero in L14003 the old visitors contribute such
differences. Long suffixes with a large increase after an interior
minimum can still contribute. Neither a sign for the entire
displacement nor convergence of every trajectory follows.

## Roadmap

The uniform estimate concerns short suffixes. The stronger
control of long suffixes allows exceptional height exponents.
