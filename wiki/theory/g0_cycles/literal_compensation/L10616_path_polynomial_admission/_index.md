---
name: theory/g0_cycles/literal_compensation/L10616_path_polynomial_admission
desc: "A path-polynomial multiple transfers full native admission at coprime counts, but need not decrease primitive-period/maximum rank."
tags: []
sources: []
id: L10616
statement: |
  Let m>=3 be odd, K,A positive with gcd(K,A)=1, and e,f positive
  exponent words of counts(K,A). For a word w put S_i=sum_(j<i)w_j,
  n_i=K S_i+A(K-1-i), and P_w(t)=sum_i t^(n_i-min_j n_j).
  Write D=2^A-m^K and g(w)=abs(D)/gcd(abs(D),C(w)). If P_e divides
  P_f in Z[t], then g(f) divides g(e). Thus every odd offset admitting
  e also admits f. This implication gives no strict rank conclusion:
  for m=5, e=(1,3,3), f=(1,1,5), the ordinary cycles have maxima
  43 and 83, respectively, although P_f=(t^4-t^2+1)P_e.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:40:06Z
---

# theory/g0_cycles/literal_compensation/L10616_path_polynomial_admission

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10616_path_polynomial_admission/_proof|_proof]]: A path-polynomial multiple transfers full native admission at coprime counts, but need not decrease primitive-period/maximum rank.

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
