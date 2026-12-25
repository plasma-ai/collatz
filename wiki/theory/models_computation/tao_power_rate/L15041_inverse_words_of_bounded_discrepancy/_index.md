---
name: theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy
desc: |
  The largest frequency guaranteed at all roots occurs
  on an infinite word at each root. Below it, bounded
  discrepancy preserves the dimension at each root.
tags: []
sources: []
id: L15041
statement: |
  For ternary unit roots allow z -> 2z and z -> (2z-1)/3,
  always staying a unit. Let J_j count moves of the second
  kind through time j. Put f(p)=H_2(p)-p log_2(3) in bits
  and let p_* be its positive zero. For p=n/H in a compact
  subinterval of (0,p_*), require J_H=n, last move of the
  second kind and real offset at most any fixed eta>0.
  With |J_j-pj|<=C throughout, the minimum count over roots
  is 2^(H f(p)+o(H)) iff C tends to infinity. At each root
  every 0<p<=p_* occurs as a limiting frequency, with the
  same offset bound. The binary prefix dimension is f(p)
  for Haar almost every root. At p<p_* the subset with
  sup_j |J_j-pj|<infinity has dimension f(p) at every
  root. [map: inverse]
status: proved
tier: 0
depends_on: [L14148, L14301, L14505]
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_proof|_proof]]: Count the words between two lines and concatenate them.
Apply the weighted block bound to the upper estimate.

***

**The frequency can be specified on a single infinite path.**

## Statement

Use the two moves in the statement and code them by $0,1$ in
that order. Write $S_i$ for the successive positions of the
ones, starting at one, and measure the offset

$$
 U_j=\sum_{i\le J_j}3^{i-1}2^{-S_i}
$$

as a rational number in the usual real order. Let
$R_C(y;H,n)$ count legal paths from a ternary unit $y$
with the stated restrictions.

* For $C\to\infty$ the count has the full exponential rate
  $f(p)$ both in the minimum and at Haar almost every root.
  Allow $C=\infty$. The minimum is the same on positive odd
  integers prime to three.
* For each $\epsilon>0$ some fixed $C$ gives at least
  $2^{H(f(p)-\epsilon)}$ choices uniformly. One can prescribe
  the final state modulo $3^d$ in any unit class for $d=o(H)$
  with allowance $C+O(d)$.
* For each fixed finite $C$ the count is at most
  $2^{H f(p)+o(H)}$ at every root. This upper bound also
  allows either last bit and an unrestricted offset.

Give infinite words distance $2^{-j}$ at common prefix length
$j$. The legal words with $J_j/j\to p$ and $U_\infty\le\eta$
are nonempty for $0<p\le p_*$ and have Hausdorff dimension
at least $f(p)$ at every root. Equality holds at almost every
root. For $0<p<p_*$ the subset with bounded $J_j-pj$ has
dimension $f(p)$ at every root.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/supplied|Freund, SUPPLIED]]
gives the inverse slope and dimension conclusions by transfer.
Here the constant profile suffices. The fixed discrepancy
upper bound at every root uses the weighted block estimate.
These claims impose no upper bound on the unconstrained
frequency at an exceptional root.

**Dependency roles.** L14148 supplies the constant profile
with strict height above the target. L14301 bounds a single
class of words with fixed counts on small blocks. L14505
supplies the optional final residue with mean gap 18.

## How to verify

Read `ph_rays` and `ph_ray_dimension` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Keep the discrepancy fixed when sending the block length in
the upper estimate to infinity.

## Roadmap

No proof obligations remain for the stated bounds.
