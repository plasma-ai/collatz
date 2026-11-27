---
name: theory/g0_cycles/literal_compensation/L10620_actual_factor_closure
desc: "A proper actual source factor closes integrally exactly when its determinant divides the endpoint difference, giving a lower-period target."
tags: []
sources: []
id: L10620
statement: |
  Let b>0 be odd and let x be a positive odd integer 3x+b cycle
  with primitive odd period K, maximum M and exact exponent word e.
  For an actual proper cyclic factor u at phase i of length k<K and
  sum a, put D(u)=2^a-3^k and C(u)=sum_(j<k)3^(k-1-j)2^(prefix_j u).
  If D(u)>0, its positive periodic root is
  x*(u)=bC(u)/D(u)=x_i+2^a(x_(i+k)-x_i)/D(u).
  It is integral iff D(u) divides x_(i+k)-x_i. In that event all
  target phases are positive odd integers, every row and the seam
  hold, and the primitive target period is at most k<K. Necessarily
  0<D(u)<=abs(x_(i+k)-x_i)<M. At b=1, excluding powers of (2)
  ensures the target is nontrivial.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:40:06Z
---

# theory/g0_cycles/literal_compensation/L10620_actual_factor_closure

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10620_actual_factor_closure/_proof|_proof]]: A proper actual source factor closes integrally exactly when its determinant divides the endpoint difference, giving a lower-period target.

***

**Standing.** Tier 0, without independent whole-statement review.
The [proof](_proof.md) is author-recorded. No solution of L526 is claimed.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/half_folds/_index|The half-fold sketch states the source-conditioned use and its remaining ordinary-source gap]].
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/half_folds/evidence/_index|The evidence contract gives the exact inputs, finite domains and replay instructions]].
From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/half_folds/evidence/main.py`.
Checks remain active under optimization; they do not prove an open supply assertion.



## Roadmap

The stated result has no open clause. The unrestricted ordinary-source lower-rank supplier remains open in the linked sketch.
