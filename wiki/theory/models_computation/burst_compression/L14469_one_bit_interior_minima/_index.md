---
name: theory/models_computation/burst_compression/L14469_one_bit_interior_minima
desc: |
  A single bit at 6n+2 changes one entry of the interior matrix.
  The content times the first n−2 minima has binary logarithm
  −(log₂ 3)n² + O(n log n). This limits how far the uniform
  lower bound in L12757 can be strengthened.
tags: []
sources: []
id: L14469
statement: |
  For n>=4 use the base-three interior lattice of L12748 with
  epsilon_(6n+2)=1 and every other prefix bit zero. Write g
  for the part prime to six of the gcd of all maximal minors
  of the normalized equation matrix and lambda_i for the
  successive sup-norm minima with weights 9^(-w_k).
  Put r=n-2, H=(n-1)(n-2)/2, C=product_(j>=1)(1-(8/9)^j)^(-1)
  and D_t=product_(j=1)^t(9^j-8^j). Then g=product_(t=1)^r D_t.
  Every integral kernel vector has last coordinate divisible
  by D_(n-1). The first r minima are attained in the sublattice
  with last coordinate zero. Their product times g lies in
  [9^(-H) C^(-r)/r!, 9^(-H) C^r] and exceeds 2^(-4n^2).
  Hence no uniform lower bound 2^(-c n^2) for all binary
  prefixes holds with c<log_2 3. [map: evaluated base-three profiles]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:44:55Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/burst_compression/L14469_one_bit_interior_minima

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L14469_one_bit_interior_minima/_proof|_proof]]: Compute both image indices by Vandermonde minors. The
unchanged Gaussian rows form a primitive basis on the
shortened rectangle. A complementary minor bounds their
weighted volume from below.

***

**The coefficient of $n^2$ in the negative binary logarithm of
the content times the first $n-2$ minima is exactly $\log_2 3$
for the prefix with its sole one at $6n+2$.**

## Statement

For $n\ge4$ use the interior lattice of
[[theory/models_computation/burst_compression/L12748_interior_weighted_covolume/_index|L12748]]
at base three. Set $\epsilon_{6n+2}=1$ and all other bits to zero.
The [proof](_proof.md) gives the matrix and weights.
Let $g$ be the part prime to six of the gcd of its maximal minors
and let $\lambda_i$ be the successive minima in weighted sup norm.
Write
$$
 r=n-2,\quad H=(n-1)(n-2)/2,\quad
 D_t=\prod_{j=1}^t(9^j-8^j),\quad C=\prod_{j\ge1}(1-(8/9)^j)^{-1}.
$$
Then $g=\prod_{t=1}^r D_t$. Every integral kernel vector has
last coordinate divisible by $D_{n-1}$. The sublattice with
last coordinate zero realizes the first $r$ minima, and
$$
 \frac{9^{-H}}{r!\,C^r}\le g\prod_{i=1}^r\lambda_i
       \le 9^{-H} C^r,\qquad
 g\prod_{i=1}^r\lambda_i>2^{-4n^2}.
$$

## What it says

The middle product is $2^{-(\log_2 3)n^2+O(n\log n)}$.
The upper bound rules out any uniform exponent smaller than
$\log_2 3$ in the question of
[[theory/models_computation/burst_compression/L12757_uniform_interior_content_product/_index|L12757]].
The lower bound accounts for the entire integer kernel.

## What it does not give

This prefix satisfies the proposed exponent four. The estimates
give no lower bound for arbitrary prefixes or existence of a
corresponding ordinary orbit.

## What was on file and what is new

[[theory/models_computation/burst_compression/L12749_interior_edge_replacements/_proof|L12749]]
gives the zero-word Gaussian rows and rational spans for other
boundary words. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/interior|interior calculation]]
certifies selected finite products. The change at $6n+2$ permits
an exact content calculation and a matching quadratic exponent
for all $n$. The endpoint ideals of
[[theory/models_computation/burst_compression/L12765_near_right_complete_endpoint_ideals/_index|L12765]]
concern the full rectangle and a bit at $9n-2$.

**The search behind "new".** On 2026-12-23 a search of the ledger,
theory, research and library cards covered L12757, edgeRR and
interior content. The comparison also used the Gaussian edge
formulas and the selected interior sections. No literature
search was made.

## Standing

Proved at tier 0. Working notes on the one-bit perturbation
gave the upper bound. A separate Gemini 4 Neon reader of those
notes reported checks of the construction at small orders.
The report does not establish independence
from the writer or this author. The card author derived both
bounds, including the exact index, the restriction of the first
minima and the determinant estimate. The earlier reading does
not cover these additions.

**Dependency roles.** The cited pages give conventions and
comparisons. The proof derives the Gaussian rows and index
calculations directly.

## How to verify

In the [proof](_proof.md) check the changed entry using the
strict prefix convention. Compare the indices with and without
its column. Check primitivity before using the even-column
determinant for the lower bound.

## Roadmap

For dispersed changes, determine how many short directions
can remain after the content falls. The argument here uses a
single changed column.
