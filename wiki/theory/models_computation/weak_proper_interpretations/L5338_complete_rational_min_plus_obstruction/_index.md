---
name: theory/models_computation/weak_proper_interpretations/L5338_complete_rational_min_plus_obstruction
desc: "Complete rational min-plus systems have exact finite deterministic control and cannot be both weak and proper."
tags: []
sources: []
id: L5338
statement: |
  Let F,T be finite-dimensional min-plus matrices all of whose entries are finite rational numbers, with initial and terminal weights rational or +infinity. If the canonical value is finite at every positive integer and weak under every shortcut Collatz step from n>=2, it is not uniformly proper. After clearing denominators, the value has an exact finite deterministic weighted-automaton representation obtained by subtracting the minimum row coordinate after every digit.
status: proved
tier: 0
depends_on: ["L5336"]
created: 2026-10-27T00:20:00Z
updated: 2026-10-27T00:33:55Z
---

# theory/models_computation/weak_proper_interpretations/L5338_complete_rational_min_plus_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5338_complete_rational_min_plus_obstruction/_proof|_proof]]: Author proof with exact hypotheses, integral comparisons, and stated limits.

[[theory/models_computation/weak_proper_interpretations/L5338_complete_rational_min_plus_obstruction/evidence/_index|evidence/]]: Exact finite arithmetic, structural identities and negative controls; the universal proof remains a prose argument.

***

## Direction-sensitive reduction

The normalized control construction preserves the scalar value and its
weak inequality. It does not negate the value. Complete digit matrices
and rational finite weights are substantive premises. Missing initial
or terminal weights are allowed, subject to finiteness of every word,
including the empty word representing 1.

A length clock gives exact finite fits of the weakness constraints and
uniform properness, but fails outside the fitted window. The proof and
evidence retain that negative control explicitly.


## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent
whole-statement examination. Its finite evidence tests the explicitly
described identities and examples; it does not verify the asymptotic proof.
From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5338_complete_rational_min_plus_obstruction/evidence/main.py`.
The checker also works under `python -O` and resolves inputs relative to
its own file. It uses no solver or cached success record.

## Roadmap

The stated result has no remaining mathematical gap at author standing.
The [[research/models_computation/weak_proper_interpretations/_index|boundedness construction]] remains open.
