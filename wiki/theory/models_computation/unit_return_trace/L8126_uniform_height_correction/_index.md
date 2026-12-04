---
name: theory/models_computation/unit_return_trace/L8126_uniform_height_correction
title: "Uniform integer-height correction for dyadic cycle exclusion"
desc: "An explicit open boundary equation is equivalent to excluding every nonterminal positive integer Collatz cycle."
id: "L8126"
statement: "For every odd H>=3 there exists an integer function w_H on the odd integers n with 3<=n<=H, extended by zero at 1 and above H, such that w_H(n)-w_H(oddpart(3n+1))=1 for every odd n in that interval."
status: "open"
depends_on: ["L8122"]
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T21:59:39Z
---

# Uniform integer-height correction for dyadic cycle exclusion

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8126_uniform_height_correction/_discussion|_discussion]]: An explicit open boundary equation is equivalent to excluding every nonterminal positive integer Collatz cycle.

[[theory/models_computation/unit_return_trace/L8126_uniform_height_correction/evidence/_index|evidence/]]: Exact construction checks and retained inputs for the stated clauses.

***

This is the exact unresolved step. The finite tests at \(H=255,1023,4095,16383\) construct corrections by eliminating the finite graph; they do not provide a uniform construction. The argument makes no claim about divergent trajectories, which may leave every bounded graph through its upper boundary.

The literal anchored-return formulation is proved equivalent in [[theory/models_computation/unit_return_trace/L8122_raw_binary_core/_index|L8122]]. The [[theory/models_computation/unit_return_trace/L8121_relative_prefix_maps/_index|relative pair construction]] and [[theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/_index|potential obstructions]] explain which attempted boundary evaluations leave this equation open.

**Standing.** Open. No exclusion theorem is established.

**Dependency roles.** [[theory/models_computation/unit_return_trace/L8122_raw_binary_core/_index|L8122]] supplies the proved equivalence between a literal anchored hit and a positive integral unit return.

## How to verify

Read _discussion.md. The [executable evidence](evidence/_index.md) gives the exact finite scope and runs from an ordinary clone.

## Roadmap

The uniform construction is missing. Finite graph elimination is a first test, not its replacement. The [[research/models_computation/unit_return_trace/_index|research argument]] gives the consumer, controls and remaining gap.

[[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|The arithmetic boundary law constructs a correction candidate without graph elimination]]. [[theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment/_index|Its remaining exponential-moment input is open]]; [[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_index|the conditional criterion shows how it would discharge this uniform equation through cycle exclusion]].
