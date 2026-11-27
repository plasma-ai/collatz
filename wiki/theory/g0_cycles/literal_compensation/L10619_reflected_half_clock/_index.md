---
name: theory/g0_cycles/literal_compensation/L10619_reflected_half_clock
desc: "The reflected half-clock seam and a signed coefficient recurrence give an exact integer-fold consumer, without a nonemptiness theorem."
tags: []
sources: []
id: L10619
statement: |
  Let b>0 be odd and let x be a positive odd integer 3x+b cycle
  with original primitive period 2k, exponent total 2a and word e.
  Define d_i=sum_(j=0..k-1)e_(i+j)-a and z_i=2^d_i x_(i+k).
  For r_i=alpha_i*x_i+(1-alpha_i)*z_i, the proportional half-clock
  seam r_k=2^(-d_0)r_0 is equivalent to alpha_k=1-alpha_0.
  Positive integer states r_i with h_i=v2(r_i) and
  2^e_i r_(i+1)=3r_i+b2^h_i yield a positive odd integer target
  y_i=r_i/2^h_i of counts(k,a) if that seam holds. The coefficients
  obey the exact recurrence displayed in the proof, with a nonzero
  denominator. A normalized completion at cap H exists exactly for
  such traces satisfying 0<=h_i<=H, 0<=h_i-d_i<=H and minimum zero
  over these two lists; its seed lies in x_0<=r_0<=2^H*x_0.
  The consumer supplies no admitted seed. A constant alpha with only
  a common dyadic rescaling cannot produce this fold for a primitive
  source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:40:06Z
---

# theory/g0_cycles/literal_compensation/L10619_reflected_half_clock

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10619_reflected_half_clock/_proof|_proof]]: The reflected half-clock seam and a signed coefficient recurrence give an exact integer-fold consumer, without a nonemptiness theorem.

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
