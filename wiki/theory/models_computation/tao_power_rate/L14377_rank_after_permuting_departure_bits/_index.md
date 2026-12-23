---
name: theory/models_computation/tao_power_rate/L14377_rank_after_permuting_departure_bits
desc: |
  Permute a fixed positive fraction of the initial shortcut
  parities and decode each new word. For a component indicator
  or a finite visit test, polynomial rank improves on the best
  constant by only o(1) in mean square, even on samples selected
  by the prefix count and suffix. This measures rank on words.
tags: []
sources: []
id: L14377
statement: |
  Let w be a uniform binary word of length r conditioned on a
  nonempty event E determined by the count of ones in its first
  s positions and the remaining bits, 0<=s<=r. For a centered
  real function F on E put V=E_w F^2. Choose disjoint blocks in
  the prefix of lengths n_i>=5. Let P_i average over permutations
  of block i, P=product_i(I-P_i), L=E_w (F-PF)^2 and
  D=product_i(n_i-1). Take rows F(gw) uniformly over either the
  product of the block groups or all prefix permutations. For
  K the average of the outer products of the rows in L^2(E),
  the sum of its h largest eigenvalues, padded by zeros, is
  at most L+min(1,h/D)(V-L) for every integer h>=0.
  Assume the finite-place rational Subspace Theorem for the
  following application. On positive integers use T(2x)=x,
  T(2x+1)=3x+2. Decode w as the unique start in [1,2^r] with
  these departure parities in order. Take f(w) to indicate
  membership of the start in a fixed union of meeting components
  (separate times allowed) or a visit to a fixed positive z at
  some date 0 through 256r. Let p be the natural density of the
  union or of eventual visitors to z, respectively. Fix A,B>0,
  0<v<=1, s=floor(vr), h=floor(r^A). Uniformly over E with
  unconditioned probability >=r^(-B), as r tends to infinity,
  E_w f tends to p and for F=f-E_w f and all prefix permutations
  the sum of the h largest eigenvalues tends to zero. The least
  mean squared error of a real matrix of rank at most h for the
  rows f(gw), with uniform rows and columns, tends to p(1-p).
  This limit is positive for z=5. For z=1 it vanishes iff every
  positive integer reaches one. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13782, L13794, L13817, L13897]
created: 2026-12-23T00:40:49Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14377_rank_after_permuting_departure_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14377_rank_after_permuting_departure_bits/_proof|_proof]]: A product of permutation groups forces large eigenspaces on
the part with mean zero in every block. Two progression
estimates remove each block mean even after conditioning
on an event of inverse polynomial probability.

***

**Permuting departure bits gives a matrix whose best approximation
of any fixed polynomial rank saves only $o(1)$ over the best
constant.** This holds even after fixing the central prefix count.

## Statement

Take a uniform word $w\in\{0,1\}^r$ conditional on a nonempty event
$E$ read from the count of ones in the first $s$ positions and the
suffix from $s$ on. Positions start at zero and $0\le s\le r$.
Use real $L^2$ with this conditional probability. For a centered
function $F$ and uniform permutation $g$ of the prefix, put
$$
 F_g(w)=F(gw),\qquad V=\|F\|_2^2,\qquad
 K u=\mathbb E_g\big[\langle u,F_g\rangle F_g\big].
$$
List the eigenvalues of $K$ in decreasing order, padded by zeros.

Choose disjoint blocks in the prefix of lengths $n_i\ge5$.
Write $P_i$ for averaging over the permutations of block $i$. Put
$$
 P=\prod_i(I-P_i),\qquad D=\prod_i(n_i-1),\qquad
 L=\|(I-P)F\|_2^2\le\sum_i\|P_iF\|_2^2.
$$
For every integer $h\ge0$,
$$
 \sum_{j=1}^h\lambda_j(K)\le L+\min(1,h/D)(V-L).             \tag{1}
$$
The same bound holds for $g$ uniform in the product of the block
groups. This finite estimate uses no arithmetic hypothesis.

For the application assume the finite-place rational Subspace
Theorem. On positive integers use $T(2x)=x$, $T(2x+1)=3x+2$.
Let $x(w)$ be the unique start in $[1,2^r]$ with departure bits
$T^i x(w)\bmod 2=w_i$ for $0\le i<r$. Use either of two functions.

- Let $f(w)$ indicate that $x(w)$ belongs to a fixed union of
  components. Two starts belong to the same component if their
  paths meet at possibly different dates. Let $p$ be the natural
  density of this union.
- Let $f(w)$ indicate that $T^i x(w)=z$ for some $0\le i\le256r$,
  for a fixed positive integer $z$. Let $p$ be the natural density
  of all eventual visitors to $z$.

Fix $A,B>0$ and $0<v\le1$. Set $s=\lfloor vr\rfloor$,
$h=\lfloor r^A\rfloor$. Use all prefix permutations and take
$F=f-\mathbb E_w f$. Uniformly over the indicated events $E$ of
unconditioned probability at least $r^{-B}$, as $r\to\infty$,
$$
 \mathbb E_w f\longrightarrow p,\qquad
 \sum_{j=1}^h\lambda_j(K)=o(1),\qquad
 \min_{\operatorname{rank} M\le h}
 \mathbb E_{g,w}|f(gw)-M_{g,w}|^2\longrightarrow p(1-p).     \tag{2}
$$
The matrices are real. Rows and columns have uniform weights
on the prefix permutations and on $E$, independently.

## What it says

One may fit the approximation after seeing the entire matrix.
For instance, fixing the prefix count to $\lfloor s/2\rfloor$
has probability of order $r^{-1/2}$, so (2) applies with $B=1$.
The limit for $z=5$ is strictly positive. For $z=1$ it is zero
exactly when every positive integer reaches one.

## What it does not give

The many directions required for positive limiting variance are
functions of parity words. A permuted row need not be invariant
on meeting components of the original starts. The rank estimate
therefore supplies no comparable lower bound on their number.
It does not evaluate the density of visitors to one.

## Comparison

[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]
resamples intervals of the binary digits of the starting integer.
[[theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_index|L14140]]
uses those comparisons to locate the Walsh variance of a mark.
Here each row reorders the actual departure parities, preserving
the prefix count and every bit of the suffix. The estimate controls
the sum of the largest eigenvalues over all those rows.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on permutations of parity words. Two Astra readers,
independent of the writer and of the author of this card, checked
the finite estimate and the conditional limit, including the
treatment of early visits. The author derived the projection
bound, the two comparisons of laws and the visit tests here.
The inputs below are used at their recorded standing. No
independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
gives the density of the invariant union.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
gives the limiting first site law for a singleton adjoined to the
tilted minima. This supplies both the visitor density and tightness
for bounding late hits.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
removes the first congruence with an arbitrary inverse log power.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1) and its final mean comparison]]
remove the second congruence uniformly for each retained word.
L13794 imports the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimension with fixed forms. The library checked the
statement against the page image.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at ternary precision zero gives positive visitor masses for odd
targets prime to three. All five claims are at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14377_rank_after_permuting_departure_bits/_proof|proof]]
restrict each nonzero invariant eigenspace to one count slice.
Check the dimension there before averaging over cosets. In the
arithmetic comparison remove early visits through date $r$ and
track which error is divided by the probability of $E$.

## Roadmap

For $z=1$ a subsequence with vanishing approximation error at
one fixed polynomial rank budget would suffice for convergence.
The test at $5$ shows why a bound uniform over targets cannot
supply this.
