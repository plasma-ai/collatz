---
name: theory/models_computation/L9551_distinct_residue_fast
desc: "An exponential original-source floor for distinct high-odd-density canonical paths implies a precisely matched FAST exclusion."
tags: []
sources: []
id: L9551
statement: |
  Fix C>0 and 0<=p<1 with p<(1+1/C)/log2(3). Suppose there
  are beta>0 and m0 such that every integer 0<x<2^m, m>=m0, whose
  first m+1 native plus-three values are distinct and whose first m
  steps have at least p*m odd inputs satisfies x>=2^(beta*m).
  Then no divergent positive integer orbit has x_n>=2^(n/C) infinitely
  often. In particular no such orbit has record times tau_i<=C log2(R_i)
  eventually. The source-floor hypothesis remains open.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T09:03:17Z
---

# theory/models_computation/L9551_distinct_residue_fast

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9551_distinct_residue_fast/_proof|_proof]]: An exponential original-source floor for distinct high-odd-density canonical paths implies a precisely matched FAST exclusion.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9551_distinct_residue_fast/_proof|proof]] gives the
complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks
the exact native arithmetic and finite interfaces; it is not independent
verification or a uniform asymptotic estimate.

## Roadmap

The conditional FAST implication is complete. Its distinct canonical
source floor is the open arithmetic input in the
[[research/record_depth_duality/escaping_images/residue_fast|residue analysis]].
For the concrete pressure candidate yielding any depth constant $C>16/\log_2(4/3)+4$,
$C=43$ and $p=16/25$ satisfy the required strict inequality.
Both that pressure and this source floor remain unproved.
