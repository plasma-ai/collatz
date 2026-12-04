---
name: theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion
title: "Cycle exclusions for specified mechanical edit classes"
desc: "Cycle exclusions for specified mechanical edit classes."
id: "L8158"
statement: "A primitive nonterminal positive integer 3x+1 cycle cannot have an exponent word obtained by at most one cyclic adjacent exchange of unequal letters from a gap-one mechanical word. More generally, for r>=10^6 it cannot be obtained by k such exchanges from a mechanical word on {1,2} when k<=sqrt(r)/2. If the exchanged pairs are pairwise disjoint, the larger range k<=r/(100 log_3(r)), r>=10^6 is excluded. Coprime and noncoprime mechanical bases are included. No claim covers arbitrary edit counts or the finite remainders of the two growing-edit classes."
status: "proved"
depends_on: ["L8155", "L8157", "L8151"]
tier: 0
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Cycle exclusions for specified mechanical edit classes

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion/_proof|_proof]]: Exact argument, finite certificates, and scope.

***

A primitive nonterminal positive integer 3x+1 cycle cannot have an exponent word obtained by at most one cyclic adjacent exchange of unequal letters from a gap-one mechanical word. More generally, for r>=10^6 it cannot be obtained by k such exchanges from a mechanical word on {1,2} when k<=sqrt(r)/2. If the exchanged pairs are pairwise disjoint, the larger range k<=r/(100 log_3(r)), r>=10^6 is excluded. Coprime and noncoprime mechanical bases are included. No claim covers arbitrary edit counts or the finite remainders of the two growing-edit classes.

The argument closes the one-exchange remainder and gives two explicit growing-edit scopes. It allows proper common factors of C and D; coprimality is neither assumed nor concluded.

## Evidence and standing

Author-recorded tier 0. [[theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion/_proof|The proof gives the argument and its exact hypotheses]].
[[research/models_computation/unit_return_trace/height_carry/evidence/_index|The shared evidence reconstructs the finite certificates and exact controls]].
No independent review or Lean warrant is asserted. Any use of the effective
irrationality measure retains the published-source qualification stated on L328.

## Roadmap

The stated result is complete at author level.
[[research/models_computation/unit_return_trace/height_carry/_index|The complete cycle-exclusion sketch marks the remaining wide-word and signed-boundary gap]].
