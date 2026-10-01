---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/MALFORMED_AUDIT_FORMULATION
title: P-3 malformed-string audit registered before computation
desc: |
  Pre-registration for the static controller-factorization audit over
  all 223 compact rules.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# P-3 malformed-string audit registered before computation

***

Attack the next named gap directly on the generated 223-rule system. Mechanically check every rule for the syntactic invariants needed by a controller-factorization proof:

- each rule has exactly one controller on each side (no controller creation, loss, duplication, or crossing);
- marker counts for L,R,C,E are individually preserved;
- the only rules leaving a round-boundary S controller are depth choices adjacent to L;
- the only rules creating S are BACK handoffs adjacent to L;
- phase families have the registered directions/finite index progress;
- ternary and counter alphabets are disjoint.

PASS is only a syntactic factorization check. Then write the mathematical argument that an arbitrary-string infinite rewrite must contain one controller completing infinitely many exact arithmetic rounds. Any failure names the first malformed-string escape.
