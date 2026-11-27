---
name: theory/models_computation/source_elimination/L10440_native_exit_inverse_cost
title: "A native exit with a complete finite power exclusion and inverse cost bound"
desc: "One prescribed positive original has no power-endpoint merger in the full 2687-clock square and no incoming-word payment within an explicit large even budget at those cuts."
tags: []
sources: []
id: L10440
statement: >-
  Let j_E be the prescribed integer printed in the proof and retained as
  eoe_j in native_inputs.json, and let N,A,n,R be its stated original
  parameterization. Put x0=3^A-10 and z0=3^(A+3)-1. Their native pair
  has states z=27x+92 at clock770,81z=x+1 at1192, one return E^6OO,
  and81z=x+10 at1203. For every m>=1 and independent clocks0<=t,s<=2687,
  T^t(x0) is unequal to T^s(3^m-1). Put h=5378,
  E=floor(sqrt(floor(N/100)))-h and J=(E+1)(E+h). E is positive.
  At every cut t<=2687, every finite native inverse word from T^t(x0)+1
  with at most E inverse-even letters has endpoint H>2^N>R, with no
  imposed inverse-odd count cap. Thus no such incoming word pays the
  unchanged original. Later cuts, larger even budgets, donor initial
  power-ascent segments and unrestricted all-clock merger remain outside
  this conclusion.
status: proved
tier: 0
depends_on: [L5511]
created: 2026-10-28T14:30:00Z
updated: 2026-10-28T14:58:43Z
---

# A native exit with a complete finite power exclusion and inverse cost bound

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10440_native_exit_inverse_cost/_proof|_proof]]: One prescribed positive original has no power-endpoint merger in the full 2687-clock square and no incoming-word payment within an explicit large even budget at those cuts.

[[theory/models_computation/source_elimination/L10440_native_exit_inverse_cost/evidence/_index|evidence/]]: Complete finite power query and exact inequalities supporting the native inverse cost bound in L10440.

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
uv run --no-sync python wiki/theory/models_computation/source_elimination/L10440_native_exit_inverse_cost/evidence/main.py
```

The claim entry runs the complete required group of the shared evidence,
including its fresh input producer. Its finite checks support the
written reduction; the limitations in the statement remain in force.

## Roadmap

The scoped claim has no mathematical gap in its recorded argument.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_exit_transport|next construction]] must supply
native incoming words with the original price across arbitrary actual
exits; the present statement does not supply that global implication.
