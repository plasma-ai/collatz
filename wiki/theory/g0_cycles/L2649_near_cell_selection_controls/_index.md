---
name: theory/g0_cycles/L2649_near_cell_selection_controls
desc: "Exact full-denominator signed repairs and genuine stratum minima at counts (17,27), including the least nonfixed 3x+14303 cycle."
tags: []
sources: []
id: L2649
statement: |
  At (K,A)=(17,27), D=5077565, the three sources specified in the
  proof, at forcings 14303,14303,71515, have positive literal
  same-forcing targets of strictly smaller original rank. The
  signed multipliers have reduced odd denominators 2482443,
  30675179,3073071499 respectively, all coprime to the full D.
  Every mass and trace row holds. No rotation of these targets is
  in the corresponding bounded height box
  0<=r_i<=floor(log_2(max(x)/x_i)). The globally least nonfixed
  positive 3x+14303 cycle has primitive odd period 17 and maximum
  3618751, with the word specified in the proof. Separately, the
  same-count minimum for forcing 355 has minimum 30449, maximum
  117203 and ten states below half its maximum; its counts are
  coprime and satisfy 2^(A*(K-1))<2*3^(K*(K-1)). Hence even a
  complete same-count minimum in this near cell, with normalized
  minimum greater than three and spread below four, need not have
  at most four low states. These are changed-forcing controls,
  not counterexamples to ordinary Collatz cycle exclusion.
status: proved
tier: 0
depends_on: [L2646, L2648]
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2649_near_cell_selection_controls

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2649_near_cell_selection_controls/_proof|_proof]]: Exact source-target witnesses and the finite reduction proving least original rank at forcing 14303.

***

These are finite constructions and a complete bounded-period reduction.
They distinguish failure of a restricted family from a genuine minimum.
The [[research/g0_cycles/trace_integrality/selection_geometry/finite_tests|finite account]] states the words, counts, counterexamples and limitations.

**Dependency roles.** [[theory/g0_cycles/L2646_full_dyadic_signed_transport/_index|L2646 supplies the full-denominator signed mass and trace certificate]];
[[theory/g0_cycles/L2648_complete_maximum_cone/_index|L2648 supplies the exact maximum criterion used on the repaired pairs]].

**Standing.** Author-recorded proof and computation, tier 0. Read
[_proof.md](_proof.md) and run, from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/selection_geometry/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/selection_geometry/evidence/_index|evidence contract]] specifies the complete domains.
No ordinary-source target-existence theorem or independent review is claimed.

## Roadmap

The stated finite signed repairs and stratum-minimum controls are closed at author standing (tier 0; no independent review or Lean formalization). Establishing an ordinary-source target-existence theorem in [[research/g0_cycles/trace_integrality/selection_geometry/_index|the selection-geometry sketch]] remains open.
