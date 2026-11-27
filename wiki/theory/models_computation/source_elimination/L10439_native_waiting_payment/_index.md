---
name: theory/models_computation/source_elimination/L10439_native_waiting_payment
title: "Native waiting families with an actual original payment"
desc: "Every guarded P(EOO)^sV word has ordinary positive lifts and a literal cheaper power-donor merger, including the unchanged contrary original."
tags: []
sources: []
id: L10439
statement: >-
  For the shortcut 3x+1 map, use N=181549864782+188286357654*j,
  A=2N/3+2, n=2^30*(2^(N+6)+17)/3^23-5 and R=n+1, with j>=0.
  Let the exact binary words P,V be those in the proof and the retained
  native_inputs.json, of lengths767 and135. For each s>=0 the word
  W_s=P(011)^sV is native from x0=3^A-10 on a nonempty class
  j=j_s modulo2^(898+3s). On that class the original head n and each
  canonical power donor head2^(A+d)-1, d=3 or31, literally meet at
  head clocks N+938+3s and A+d+902+3s. Both donor ranks are below R.
  After P the pair state is z=27x+263; exactly s native EOO waits
  raise v3(x+10) from75 to75+2s. For s=0 the least class representative
  is the prescribed paid integer j_* printed in the proof, so its actual
  contrary continuation pays at endpoint clock902. This is a guarded
  family, not coverage of every original or every first exit.
status: proved
tier: 0
depends_on: [L5511]
created: 2026-10-28T14:30:00Z
updated: 2026-10-28T14:58:43Z
---

# Native waiting families with an actual original payment

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10439_native_waiting_payment/_proof|_proof]]: Every guarded P(EOO)^sV word has ordinary positive lifts and a literal cheaper power-donor merger, including the unchanged contrary original.

[[theory/models_computation/source_elimination/L10439_native_waiting_payment/evidence/_index|evidence/]]: Exact native replay, donor identities and arbitrary-wait family calibrations for L10439.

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
uv run --no-sync python wiki/theory/models_computation/source_elimination/L10439_native_waiting_payment/evidence/main.py
```

The claim entry runs the complete required group of the shared evidence,
including its fresh input producer. Its finite checks support the
written reduction; the limitations in the statement remain in force.

## Roadmap

The scoped claim has no mathematical gap in its recorded argument.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_exit_transport|next construction]] must supply
native incoming words with the original price across arbitrary actual
exits; the present statement does not supply that global implication.
