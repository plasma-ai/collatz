---
name: theory/g2_divergence/L14089_diffraction_and_upward_variation
desc: |
  A single integral detects sublinear upward variation.
  The same limiting spectrum allows different peak heights
  on long records from starts reaching one.
tags: []
sources: []
id: L14089
statement: |
  For positive odd returns x_j put c=log_2 3, a=1/c,
  r_j=cj-log_2 x_j, S_j the cumulative halvings, and
  I_N(s) the squared modulus of the mean of exp(2 pi i s r_j)
  for 0<=j<N. On a fixed escape the lower limit of
  N times the integral over [0,1] of 6 I_N(s)/(5-4 cos(2 pi s))
  is at least sum over h>=1 of 2^(-h) times
  (a h^2+{ha}(1-{ha})/a). Along any subsequence convergence
  to this bound is equivalent to sublinear upward variation
  in the first S_N shortcut bits. Equivalently N I_N(s) ds
  on the circle converges weakly to the rotation measure (2).
  On that subsequence limsup I_N(s_N) <= mu({a})/a when
  s_N tends to a, with mu as in (2). There are starts of
  bit height (c+o(1))N reaching one, staying strictly above the
  start through S_N, with the same minimum integral in the
  limit. One family attains the peak bound at a and a second
  has uniformly vanishing intensities on compact sets off
  the integers. The finite comparison uses the finite-place
  rational Subspace Theorem.
  [map: odd returns of positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13794, L13872, L13889, L14074]
created: 2026-12-17T23:35:41Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14089_diffraction_and_upward_variation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14089_diffraction_and_upward_variation/_proof|_proof]]: Count occupied dates in integer windows.
Use two sets of prescribed halving counts for the finite examples.

***

**A single weighted integral detects when the odd counts of almost
all short pieces have the two values of an irrational rotation.**
It does not specify the intensity at a single frequency.

## Measurement

Start at a positive odd integer $x_0$ and put
$$
 g_j=v_2(3x_j+1),\qquad x_{j+1}=(3x_j+1)/2^{g_j},\qquad
 S_j=\sum_{i<j}g_i.
$$
The dates $S_j$ are the odd sites under the shortcut
$T(2v)=v$, $T(2v+1)=3v+2$. Use binary logarithms and put
$c=\log 3$, $a=1/c$, $e(t)=\exp(2\pi i t)$,
$$
 r_j=cj-\log x_j,\qquad I_N(s)=
 \left|\frac1N\sum_{j=0}^{N-1}e(sr_j)\right|^2,\qquad
 E_N=N\int_0^1\frac{6I_N(s)}{5-4\cos(2\pi s)}\,ds .
$$
For $M=S_N$ take $P_M$ to be the maximum over disjoint integer
intervals $[u,v)\subset[0,M)$ of the sum of
$\#\{j:u\le S_j<v\}-a(v-u)-1$. Allow the empty family.

## Limit on one escape

On any one escaping path
$$
 \liminf E_N\ge E_*=\sum_{h=1}^\infty 2^{-h}
                 (a h^2+\{ha\}(1-\{ha\})/a).                   \tag{1}
$$
Here braces denote fractional parts. On any subsequence, $E_N\to E_*$
if and only if $P_M=o(M)$. Equivalently, on that subsequence,
$$
 N I_N(s)\,ds\ \Longrightarrow\
 \mu=\frac1a\sum_{k\in\mathbb Z}|\widehat f(k)|^2\delta_{\{ka\}},
 \qquad f=1_{[0,a)}.                                           \tag{2}
$$
Use weak convergence on the circle by taking the measured density on
$[0,1)$ and identifying the endpoints. Use
$\widehat f(k)=\int_0^1 f(t)e(-kt)\,dt$.
In particular the support test at every fixed ternary precision in
[[theory/g2_divergence/L14074_upward_variation_from_individual_states/_index|L14074]]
applies at equality, sampling all $M=S_N$ shortcut dates.

Under (2), take limits on the same subsequence. For every bounded
sequence of real frequencies $s_N$ converging modulo one to $s$,
$$
                  \limsup I_N(s_N)\le \mu(\{s\})/a.             \tag{3}
$$

## Finite records

For each sufficiently large $N$ there are positive odd starts
with $\log x_0=(c+o(1))N$ reaching one and satisfying
$T^i x_0>x_0$ for $1\le i\le S_N$. Two choices have the limits
$E_N\to E_*$ and (2). In one,
$I_N(a)\to(\sin(\pi a)/(\pi a))^2$, attaining (3).
In the other, $I_N$ tends uniformly to zero on every compact set
disjoint from the integers. For the first prescribed word all
realizations reaching one require $\log x_0\ge cN-o(N)$.
These existence and height results assume the finite-place
rational Subspace Theorem.

## Roadmap

The [spectrum of a rotation](https://arxiv.org/pdf/1801.07608#page=7)
and [balance for lattice configurations](https://www.mimuw.edu.pl/~miekisz/sturmiangs.pdf#page=5)
are classical. The normalization here is per occupied date.
The estimates concern a single integral of the actual corrected
positions, and the two finite examples use the positive map.
They leave open whether any fixed positive path escapes.
