---
name: theory/g0_cycles/literal_compensation/L10615_clock_class_coordinates
desc: "Normalized integer source clocks parameterize admitted words at the same counts; the identity does not rule out source-conditioned selection."
tags: []
sources: []
id: L10615
statement: |
  Let m>=3 be odd and let b be odd, and let e be a positive exponent word with
  length K, total A, D=2^A-m^K and bD>0. Put S_i=sum_(j<i)e_j,
  W_i=m^(K-1-i)2^S_i and C(e)=sum W_i. Positive exponent words f of
  the same counts are in bijection with integer heights h normalized by
  min h=0 and f_i=e_i+h_(i+1)-h_i>=1, cyclically. If F_i is the prefix
  total of f and c=min_i(F_i-S_i), then h_i=F_i-S_i-c and
  C_h=sum W_i2^h_i=2^(-c)C(f). The periodic clock equations
  2^e_i r_(i+1)=m r_i+b2^h_i have positive integer solutions exactly
  when abs(D)/gcd(abs(D),abs(b)) divides C(f). Their odd target phases
  are y_i=r_i/2^h_i=b C(rot^i f)/D. The least height cap of this
  alignment is max(F-S)-min(F-S). This is a coordinate identity,
  with no assertion of a distinct or lower-rank admitted target.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:40:06Z
---

# theory/g0_cycles/literal_compensation/L10615_clock_class_coordinates

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10615_clock_class_coordinates/_proof|_proof]]: Normalized integer source clocks parameterize admitted words at the same counts; the identity does not rule out source-conditioned selection.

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
