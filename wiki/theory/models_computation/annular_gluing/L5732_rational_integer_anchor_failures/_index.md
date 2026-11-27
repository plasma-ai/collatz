---
name: theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures
title: "Rational P16 failures with a fixed integer anchor"
desc: "Exact rational P16 failures retain the specified integer anchor and future, short integral suffixes and one-runs at most four."
tags: []
sources: []
id: L5732
statement: "There are positive reduced odd-denominator rational P16 failures, with the literal S(x)=(3x+1)/2^v2(3x+1), first critical anchors respectively 32428961494589 and 102328708446629, and all states through T at least 33. Their full incoming words have no run of valuation ones longer than four, and their last eight and seven incoming steps respectively are integral. Their complete futures after the anchor are the actual integer futures. Neither source is an integer; its exact binary source cell in annulus 21 is empty after twenty letters. Exact sources and words are the retained rational_bridge.json inputs."
status: proved
tier: 0
depends_on: [L5720, L5728]
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# Rational P16 failures with a fixed integer anchor

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/_proof|_proof]]: Exact rational P16 failures retain the specified integer anchor and future, short integral suffixes and one-runs at most four.

[[theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/evidence/_index|evidence/]]: Exact deterministic evidence for the stated claim; author standing only.

***

Fixing an actual integer anchor, its actual future, a short integral incoming suffix and bounded one-runs does not repair the rational relaxation. The missing original-source integrality is decisive.

**Dependency roles.**
[[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|L5720 supplies the exact binary rejection test]];
[[theory/models_computation/annular_gluing/L5728_terminal_padding/_index|L5728 justifies completing horizons after the orbit reaches 1]].
These are rational counterexamples to a relaxed supplier, with no integer counterexample asserted.

**Standing.** Author-recorded proof, tier 0. No independent review, P16 proof or Collatz solution is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact scope and limitations.

## Roadmap

The stated claim is closed at author standing. The remaining uniform construction is described in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the critical-source argument]].
