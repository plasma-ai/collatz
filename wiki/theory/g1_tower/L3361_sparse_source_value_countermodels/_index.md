---
name: theory/g1_tower/L3361_sparse_source_value_countermodels
desc: "Sparse positive series can keep two rational dyadic values and almost every pure-power prefix while violating the exact word condition."
tags: []
sources: []
id: L3361
statement: |
  For each a in {3,5} there are nonnegative integer power series f
  with arbitrarily long zero strings, nonrational generating series,
  finite real f(2/a), and dyadic f(2/a)=-4. There are such series
  also satisfying dyadic f(1)=-1 and with 1+sum_(i<=m) f_i a power
  of two outside at most O(sqrt(m)) indices up to m. The second
  construction fails the full word condition: at a=3 its first pair
  is f_1=16, f_2=15, so the prefix value at one is 17 then 32.
  These are analytic countermodels, not word sources or H1 orbits.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3361_sparse_source_value_countermodels

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3361_sparse_source_value_countermodels/_proof|_proof]]: Sparse positive series can keep two rational dyadic values and almost every pure-power prefix while violating the exact word condition.

[[theory/g1_tower/L3361_sparse_source_value_countermodels/evidence/_index|evidence/]]: Exact carries and both rational evaluations in the two sparse countermodels.

***

Author-recorded, tier 0. The written argument and executable author checks have not received independent review. No whole-pillar proof is asserted.

The [proof](_proof.md) gives the stated scope and its limitations. The [evidence](evidence/_index.md) recomputes the declared finite checks.

## Roadmap

[[theory/g1_tower/L3359_formal_h1_source_price/_index|Formal H1 supplies subexponential price, which alone cannot prove mismatch]].

[[theory/g1_tower/L3362_formal_word_continuations/_index|The word-continuation theorem instead retains every prefix constraint]].
