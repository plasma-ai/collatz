---
name: theory/g0_cycles/L2462_finite_marker_anchor_obstruction
desc: "Finite endpoint escape obstructs finite marker anchors even with unbounded intermediate affine states."
tags: []
sources: []
id: L2462
statement: |
  Let S,T be finite sets of affine states lambda*x+beta, with positive
  rational 2-adic-unit lambda and rational 2-adically integral beta,
  and suppose T excludes identity. Under forced literal shortcut-bit
  transport, there are positive n,m,l such that O^n Z O^m Z O^l,
  where O=1 and Z=10, sends no member of S into T. Consequently
  a fixed finite set of states at every occurrence of a fixed O,Z
  marker cannot supply nonidentity closed state walks for every
  primitive positive-conductor formal binary source, even if
  intermediate states are unbounded. A finite positive-rational
  affine dictionary also cannot universally give a strict primitive
  exit/minimum descent by using finitely many dyadic phase offsets.
  Ordinary-source-only restrictions and unbounded anchors are outside
  both conclusions.
status: proved
tier: 0
depends_on: ["L2458"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:14:42Z
---

# theory/g0_cycles/L2462_finite_marker_anchor_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2462_finite_marker_anchor_obstruction/_proof|_proof]]: Complete author argument with its exact hypotheses, dependencies and controls.

[[theory/g0_cycles/L2462_finite_marker_anchor_obstruction/evidence/_index|evidence/]]: Deterministic exact evidence for the stated domain, with no cached-success premise.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
the complete argument and its limits. The [evidence](evidence/_index.md)
recomputes the declared exact checks. No independent review, Lean
verification or solution of L526 is claimed.

**Dependency roles.** [[theory/g0_cycles/L2458_finite_binary_fold_obstruction/_index|L2458]]
supplies the forced transport calculus and the finite unit-state
forbidden-factor result used after phase normalization. The stronger
finite-endpoint escape argument is given explicitly here.

The [[research/g0_cycles/integral_return_folding/closure_and_landing|closed-source
sketch]] uses the result only at its stated scope and retains the
missing ordinary-source coverage.

## Roadmap

The stated result has no remaining obligation at author standing.
The whole-source supplier remains open in the linked research account.
