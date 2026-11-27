---
name: theory/g0_cycles/unit_support/L7866_squareclass_neighbor_budget
desc: |
  The ternary-label injection gives a sharper integer-neighbor budget in each nonzero prime square class.
tags: []
sources: []
id: L7866
statement: |
  Let S be a finite set of s primes containing 2. For a nonzero subset c of S,
  the number of positive integers t with support(t*(t+1)) contained
  in S and square class of (t+1)/t equal to c is at most
  2^(s-|c|-1_{2 not in c}). The zero square class has no such t.
  Consequently, if a positive rational S-unit group has prime-square-class image W,
  its integer-neighbor ratios number at most the sum of these bounds
  over nonzero c in W.
status: proved
tier: 0
depends_on: [L7856]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:51Z
---

# theory/g0_cycles/unit_support/L7866_squareclass_neighbor_budget

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7866_squareclass_neighbor_budget/_proof|_proof]]: Author proof with exact hypotheses, witnesses and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
been independently reviewed. This is an intermediate result, not a
cycle-exclusion theorem.



**Dependency roles.** [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856 supplies the injective ternary labels]]. Its author-recorded standing is inherited; broader use remains conditional on that premise.

**How to verify.** Read the proof and run the shared
[exact evidence](../L7862_dense_rejected_products/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence/main.py

The evidence checks explicit witnesses and stated finite domains; the
universal assertions rest on the written proof.

## Roadmap

The stated proposition is proved at author standing. Its role and the
remaining cycle-specific forcing gap are recorded in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/generation_limits|the generation and matching analysis]].
No implication from finite null tests to a universal supplier is asserted.
