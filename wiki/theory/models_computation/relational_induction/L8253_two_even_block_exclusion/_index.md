---
name: theory/models_computation/relational_induction/L8253_two_even_block_exclusion
title: "Two even blocks cannot pay on the full reachable guard"
desc: "A complete exact finite box excludes original-priced exit heads with at most two even blocks on the r=15 full guard."
id: L8253
statement: >-
  In the full-guard setting and at the odd-run endpoint x of L8252, no native head G integral on the full reachable ternary class modulo 3^287 and containing at most two nonempty maximal E blocks satisfies 0<h<n at any actual positive source member. The exclusion includes additional binary guards and finite price intervals. It does not concern deeper ternary subguards or meetings after x. The warrant combines L8252 with complete exact finite evaluation of the proved one- and two-block parameter boxes.
status: proved
tier: 0
depends_on: [L8252]
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T04:57:44Z
---

# Two even blocks cannot pay on the full reachable guard

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8253_two_even_block_exclusion/_proof|_proof]]: An exact complete finite box excludes full-guard heads with at most two even blocks, including finite price intervals.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** The finite calculation is part of the author proof. [[theory/models_computation/relational_induction/L8257_three_even_block_exclusion/_index|The three-block extension]] excludes one further full-guard sublanguage. Four or more blocks, deeper guards, and later meetings remain open.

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
