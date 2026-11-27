---
name: theory/g0_cycles/L2575_literal_boundary_gluing
desc: "Two actual source arcs have an exact coupled native admission law, and disjoint block-swap defects add without interaction terms."
tags: []
sources: []
id: L2575
statement: |
  Let m>1 and b be odd integers and let one literal source cycle have reduced denominator q. Keep two nonempty source arcs P,Q, separated cyclically by nonempty deleted arcs, of lengths and weights (a,k),(c,l), with four distinct shortcut boundaries x0->x1 and x2->x3; assume k+l>0. Put d=2^(a+c)-m^(k+l). The concatenated word PQ has the literal cyclic root y0=(-m^(k+l)*x0+m^l*2^a*(x1-x2)+2^(a+c)*x3)/d. For q=1 its root is integral exactly when d divides 2^c*(x3-x0)+m^l*(x1-x2). For any q0 dividing q, admission to denominator dividing q0 is exactly divisibility of the displayed numerator with Xi=q*xi by |d|*q/q0. For adjacent blocks P,Q, their carry change on interchange is (2^c-m^l)*C(P)-(2^a-m^k)*C(Q); for disjoint interchanges the weighted carry changes add exactly. These identities prove all target edges and closure when a word is selected; positivity, nontriviality and lower original primitive rank remain separate requirements.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# theory/g0_cycles/L2575_literal_boundary_gluing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2575_literal_boundary_gluing/_proof|_proof]]: Two actual source arcs have an exact coupled native admission law, and disjoint block-swap defects add without interaction terms.

***

**Standing.** Author-recorded, tier 0. No independent verification or promotion is asserted.

The [proof](_proof.md) gives the argument and its exact scope. The
[[research/g0_cycles/higher_support_literal_descent/source_rules/boundary_surgery|construction and controls]] develop its role in the
[[research/g0_cycles/higher_support_literal_descent/source_rules/_index|whole-target sketch]]. The ordinary-source supplier remains open.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_rules/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_rules/evidence/_index|evidence index]] specifies exact inputs and coverage.
Finite replay supplements the written proof and confers no independent tier.

## Roadmap

The stated theorem has no open clause. Universal ordinary-source descent is
a separate open condition in the linked sketch.
