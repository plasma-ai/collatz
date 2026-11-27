---
name: theory/models_computation/relational_induction/L8254_compound_anchor_denominator
title: "The compound-loop anchor cannot match an integer anchor"
desc: "A denominator prime to six excludes all finite affine images of integer anchors from the compound-loop center."
id: L8254
statement: >-
  For V=OOOOEOOOEEE and B=EO V^5 under formal shortcut 3x+1 branches, the fixed point of B is c=-1052249959640429666/5979447221143249 in lowest terms. For every two finite branch words F,G and every integer z, F(c) differs from G(z). The reduced denominator of F(c) has odd part 5979447221143249, whereas G(z) is dyadic rational. This is an affine-anchor obstruction, not a non-co-orbiting claim for arbitrary positive integer heads.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# The compound-loop anchor cannot match an integer anchor

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8254_compound_anchor_denominator/_proof|_proof]]: A denominator prime to six separates every compound-loop anchor image from every integer anchor image.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** The anchor separation is complete. The evidence also supplies a bounded necessary-count test for rational-center replacements, without excluding longer periods.

**Conventions.** Words act from left to right. E and O on an actual
integer trajectory require their native even and odd guards. Formal
signed anchors are used only where explicitly stated.

**Consumer.** [[research/models_computation/relational_induction/prefix_grafts/_index|The guarded prefix-graft construction]]
uses this result at its displayed scope and retains complete guard
coverage and the global decreasing-trace obligation.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/prefix_grafts/evidence/main.py
```

[[research/models_computation/relational_induction/prefix_grafts/evidence/_index|The exact evidence specification]]
separates the finite calculation, native calibrations, and the analytical
arguments carrying unbounded quantifiers.

## Roadmap

The displayed proposition is complete at author standing. The linked
research states the remaining coverage and trace problem.
