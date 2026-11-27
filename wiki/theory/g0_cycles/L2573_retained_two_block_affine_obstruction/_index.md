---
name: theory/g0_cycles/L2573_retained_two_block_affine_obstruction
desc: "No single localized affine map on two proper same-count blocks gives the retained prime cancellation and lower rank."
tags: []
sources: []
id: L2573
statement: |
  Let w=(1^12,2,3,7) be the positive rational unit-forcing source. There is no same-count target of conductor dividing 13 and lower original primitive rank that is related to this source by one nonconstant H(x)=c x+d with c,d in Z[1/6] across a partition into two proper blocks, each preserving its odd count and exponent sum. The same exclusion holds for more such blocks by merging them into two. It does not exclude a one-block full return, per-phase affine maps, changed block counts or an ordinary-source-conditioned rule.
status: proved
tier: 0
depends_on: ["L2571"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:09:20Z
---

# theory/g0_cycles/L2573_retained_two_block_affine_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2573_retained_two_block_affine_obstruction/_proof|_proof]]: No single localized affine map on two proper same-count blocks gives the retained prime cancellation and lower rank.

***

**Standing.** Author-recorded, tier 0.  No independent verification or promotion is asserted.

**Dependency role.** [[theory/g0_cycles/L2571_atomic_native_literal_descents/_index|L2571]] gives the complete target list used in the finite exclusion.

The [proof](_proof.md) gives the hypotheses, derivation and limits. The
[[research/g0_cycles/higher_support_literal_descent/source_surgery/_index|source-surgery sketch]] uses this result at its stated scope;
ordinary-source nonemptiness remains open.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/_index|evidence index]] specifies exact inputs and finite coverage.
The executable checks supplement the written argument; they do not certify the universal supplier.

## Roadmap

The stated result has no open mathematical clause. Extending it to a uniform
ordinary-source descent requires the separate supplier in the linked sketch.
