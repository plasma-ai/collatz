---
name: theory/models_computation/L7744_iterated_hull_basins
title: "Finite hull composition and its exact layer obstruction"
desc: "Every finite hull closure preserves paid edges, while explicit periodic sources defeat every fixed closure depth."
tags: []
sources: []
id: "L7744"
statement: "Let B_0 be the AP basin computed by ap_grammar.clock over closed_clock(_,4), as specified by L7741, and B_(k+1)=E_L(B_k) for the full macro hull L of L7743, with leading halvings allowed. Every finite B_k is decidable, forward closed, closed under all incoming halvings, and has an exact raw-exit clock. Patching the L7732 rank by that clock preserves all prior paid edges. Nevertheless every fixed k misses a first g edge on an explicit positive source for R^m, where R=J H J^2 H J^4 H and m=floor((160+40k+2)/47)+1. The union over k is exactly the raw-exit termination basin; no total source-selected layer bound or all-native-edge comparison is asserted."
status: proved
tier: 0
depends_on: ["L7732", "L7735", "L7741", "L7743"]
created: "2026-10-28T09:30:00Z"
updated: 2026-10-28T09:43:14Z
---

# Finite hull composition and its exact layer obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7744_iterated_hull_basins/_proof|_proof]]: Finite source-preserving closure, exact phase caps and an all-depth positive counterexample family.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.**

- [[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|L7732]] supplies the checkpoint rank and native phase lift.
- [[theory/models_computation/L7735_suffix_closed_compressed_basins/_index|L7735]] supplies the compressed-chunk base used by the finite layer bound.
- [[theory/models_computation/L7741_progression_parser_basin/_index|L7741]] supplies the total AP parser and its exact basin interface.
- [[theory/models_computation/L7743_thue_morse_hull_parser/_index|L7743]] supplies the full factor language and its uniform source bound.

**Evidence.** [[research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/_index|The exact guarded replay]] checks the retained witnesses and the stated finite reductions.
Successful finite checks do not prove all-parameter extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/hull_compatibility/_index|The comparison construction]] retains the separate open
problems of source-selected renewal, full native coverage and a finite
synchronous presentation. No solution of Collatz is asserted.
