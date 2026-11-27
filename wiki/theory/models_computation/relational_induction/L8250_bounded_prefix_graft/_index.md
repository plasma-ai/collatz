---
name: theory/models_computation/relational_induction/L8250_bounded_prefix_graft
title: "A bounded prefix joins an arbitrarily long odd ray"
desc: "An exact thirteen-letter native prefix repairs a classification that omitted early forward grafts."
id: L8250
statement: >-
  For every integer R>=2 and positive u=3 mod4 with 8(2^R u-1)+3 divisible by 3^8, put n0=2^R u-1 and h=(4096n0-5025)/6561. Then h is a positive integer below n0 and the native word O^9 E^4 takes h to T(n0); appending O^(R-1) reaches T^R(n0)=3^R u-1. The guards include the fixed unbounded progression R=2 mod4374, u=25219 mod26244. The head is not an integer ancestor of n0. All statements concern shortcut 3x+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# A bounded prefix joins an arbitrarily long odd ray

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8250_bounded_prefix_graft/_proof|_proof]]: A bounded native prefix joins an arbitrarily long odd ray at its first forward step.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** The bounded prefix must be retained before the common odd tail. This clause gives no complete coverage theorem.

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
