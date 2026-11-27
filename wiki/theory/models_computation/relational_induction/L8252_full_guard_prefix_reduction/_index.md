---
name: theory/models_computation/relational_induction/L8252_full_guard_prefix_reduction
title: "Full-guard exit heads reduce to prefixes of length at most 918"
desc: "Full affine carries bound even letters and the early meeting clock, including heads that pay only on finite intervals."
id: L8252
statement: >-
  In the r=15 source family defined in L8251, put R=2s>=168, W=2^R U, n0=W-1, and x=3^R U-1. Fix R and a progression of allowed U with the full reachable ternary modulus 3^287 and any additional binary guard. Let G be a fixed E/O word whose affine inverse head h at x is integral on this whole progression and is native with 0<h<n at at least one positive member, where n is the original source. Then G has 1<=e<=171 even letters and factors G=P O^(R-i), where P ends in E, 0<=i<=min(R,460), |P|<=i+287+e<=918, and P(h)=T^i(n0). No further ternary restriction or post-exit source word is included.
status: proved
tier: 0
depends_on: [L8251]
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# Full-guard exit heads reduce to prefixes of length at most 918

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8252_full_guard_prefix_reduction/_proof|_proof]]: Whole-carry bounds reduce every paying full-guard head at a long odd exit to a bounded early prefix.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** The reduction supplies a finite prefix problem, not a paying prefix or a universal selector. Deeper guards and later meetings remain available.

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
