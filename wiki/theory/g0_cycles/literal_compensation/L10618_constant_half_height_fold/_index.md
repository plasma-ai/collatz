---
name: theory/g0_cycles/literal_compensation/L10618_constant_half_height_fold
desc: "Constant absolute half-window discrepancy gives a literal half-fold with conductor dividing an explicit gcd; a coprime normalizer yields integer descent."
tags: []
sources: []
id: L10618
statement: |
  Let m>=3 be odd and let b be odd and let x be one positive odd integer cycle
  with original primitive odd period K=2k and exponent total A=2a.
  Let e be its exact positive exponent word. Define cyclically
  d_i=sum_(j=0..k-1)e_(i+j)-a. Suppose abs(d_i)=H>0 for every i,
  and set t=2^H, q=t+1, D0=2^a-m^k. If d_i=H put
  y_i=(x_i+t*x_(i+k))/q; if d_i=-H put
  y_i=(t*x_i+x_(i+k))/q. Then y_(i+k)=y_i, and
  f_i=(e_i+e_(i+k))/2 are positive integers with sum_(i<k)f_i=a
  and 2^f_i y_(i+1)=m y_i+b, including the seam. Every reduced
  denominator of y divides gcd(q,abs(D0)). If this gcd is one, y is
  a positive odd integer cycle with primitive odd period at most k.
  For a nontrivial ordinary 3x+1 source the target is nontrivial and
  strictly lower in original primitive-period/maximum rank. For H=1
  the coprimality condition holds automatically when m=3.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:40:06Z
---

# theory/g0_cycles/literal_compensation/L10618_constant_half_height_fold

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10618_constant_half_height_fold/_proof|_proof]]: Constant absolute half-window discrepancy gives a literal half-fold with conductor dividing an explicit gcd; a coprime normalizer yields integer descent.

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
