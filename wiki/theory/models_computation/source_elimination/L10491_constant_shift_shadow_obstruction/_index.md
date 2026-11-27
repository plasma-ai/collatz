---
name: theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction
title: "No fixed-word merger from a positive constant shift of the original head"
desc: "A reflected three-adic shadow and exact cocycle bound exclude every positive constant shift from a fixed finite-word merger with the same leading term."
tags: []
sources: []
id: L10491
statement: >-
  Let a=2^36/3^23, D=-452462283127/3^23 and n(N)=a*2^N+D.
  For every fixed positive integer delta, no pair of fixed finite native
  shortcut 3x+1 words gives a formal merger of n(N) and n(N)-2*delta
  as affine expressions in2^N. Consequently no uniformly bounded-length
  native word pairs merge those heads for infinitely many N in the
  positive integral progression N=181549864782+188286357654*j,j>=0.
  The reflected rational shadow reduces any such fixed shift to
  1<=delta<=1021, and every case is excluded by the exact cocycle and
  first-integer-entrance test. This does not exclude N-dependent word
  lengths or shifts, or donors with different leading coefficients.
status: proved
tier: 0
depends_on: [L5511]
created: 2026-10-28T14:30:00Z
updated: 2026-10-28T14:58:43Z
---

# No fixed-word merger from a positive constant shift of the original head

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction/_proof|_proof]]: A reflected three-adic shadow and exact cocycle bound exclude every positive constant shift from a fixed finite-word merger with the same leading term.

[[theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction/evidence/_index|evidence/]]: Independent rational and integer reconstructions of the fixed-shift cutoff and all 1022 cases in L10491.

***

The [complete argument](_proof.md) establishes exactly the scope in
the statement. Its inputs and executable checks are retained in the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_exit_transport|actual-exit construction]], which
explains the remaining all-original supplier and the role of this result.

**Standing.** Author-recorded proof, tier0. No independent verification,
weaker-keystone classification, pillar conclusion or proof of Collatz
is claimed. L5511 supplies the original integral progression and head
entrance; no other result is imported through that dependency.

## How to verify

From the repository root, run

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction/evidence/main.py
```

The claim entry runs the complete required group of the shared evidence,
including its fresh input producer. Its finite checks support the
written reduction; the limitations in the statement remain in force.

## Roadmap

The scoped claim has no mathematical gap in its recorded argument.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_exit_transport|next construction]] must supply
native incoming words with the original price across arbitrary actual
exits; the present statement does not supply that global implication.
