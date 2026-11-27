---
name: theory/g0_cycles/L2571_atomic_native_literal_descents
desc: "Full-modulus carry matching selects exact finite targets, including a four-source-phase closed cancellation and a coprime descent."
tags: []
sources: []
id: L2571
statement: |
  For the retained rational source w=(1^12,2,3,7), the complete same-count native search on the 13-grid returns eight lower-rank rotation classes, seven primitive five-cycles and one primitive fifteen-cycle; the ordinary 1-grid returns none. The least exchange support over those 13-grid targets is three, and the least parity-flux width is three. For source 11311213 on its native 233-grid, fifteen admitted classes include exactly one lower class, with maximum 4201/233 and minimum two exchanges. For w_4=(1^17,2,3,10), the 13-grid returns seven five-cycle classes, each of minimum flux width six; the least exchange support over those classes is six. The declared source-only greedy and primitive-aware atomic algorithms select the lower literal paths retained in the evidence; the retained greedy path ends at (1,2,1,2,2), and its closed four-phase certificate is the one in L2569. These are finite rational/native statements and a complete finite partial selector, not uniform ordinary nonemptiness.
status: proved
tier: 0
depends_on: ["L2569", "L2572"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:09:20Z
---

# theory/g0_cycles/L2571_atomic_native_literal_descents

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2571_atomic_native_literal_descents/_proof|_proof]]: Full-modulus carry matching selects exact finite targets, including a four-source-phase closed cancellation and a coprime descent.

***

**Standing.** Author-recorded, tier 0.  No independent verification or promotion is asserted.

**Dependency roles.** [[theory/g0_cycles/L2569_periodic_affine_phase_certificates/_index|L2569]] supplies the selected four-phase certificate; [[theory/g0_cycles/L2572_native_cyclic_edit_support/_index|L2572]] supplies the adaptive support lower bound.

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
