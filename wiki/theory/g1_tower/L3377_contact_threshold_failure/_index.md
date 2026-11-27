---
name: theory/g1_tower/L3377_contact_threshold_failure
desc: "A complete rank-two contact family has unbounded absolute and relative metric potential while its fully paid primitive ratio tends to zero."
tags: []
sources: []
id: L3377
statement: |
  For each control (a,eta)=(3,1),(3,-1),(5,1) and g>=2,
  choose an odd positive m satisfying
  a^3*m+(a-4)*eta=2^(g+2) mod 2^(g+3), with 4m=eta mod 3
  also imposed when a=5. The actual seed (4m-eta)/(a-2)
  begins 11 0 1 0^g 1. Its full degree-two contacted polynomial
  family has rank two, integer image Gamma_4 at bank Y=4m,
  and exact nonroot coefficient one-norm minimum 4.
  Writing t=2(2^g-1), c=2t/a, delta=4eta/a^2, its metric potential
  chi divided by its uncontacted value chi_0 is at least c^2/36,
  and chi_0>=Y^2. Thus both absolute and relative potentials are
  unbounded on actual integer prefixes. The fully paid primitive
  ratio is only 4/(Y+|delta|), tending to zero.
  This refutes fixed absolute or relative potential thresholds
  without H1 or bank-dependent hypotheses, not such conditional thresholds.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:34:58Z
---

# theory/g1_tower/L3377_contact_threshold_failure

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3377_contact_threshold_failure/_proof|_proof]]: A complete rank-two contact family has unbounded absolute and relative metric potential while its fully paid primitive ratio tends to zero.

[[theory/g1_tower/L3377_contact_threshold_failure/evidence/_index|evidence/]]: Exact author evidence for L3377, with full-prefix arithmetic and explicit limitations.

***

Author-recorded, tier 0. The [argument](_proof.md) and
[executable author checks](evidence/_index.md) have not been
independently reviewed. No proof of L527 is asserted.

## Roadmap

The unconditional fixed-potential threshold is false for the complete contact kernel. Bank-dependent or H1-conditioned conversion still requires a separate paid estimate; no identification with mixed windows is made.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/_index|The causal-selection sketch states the role of this result and the remaining actual-H1 arithmetic estimate]].
