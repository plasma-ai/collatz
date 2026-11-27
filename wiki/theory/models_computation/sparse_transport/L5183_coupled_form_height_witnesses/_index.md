---
name: theory/models_computation/sparse_transport/L5183_coupled_form_height_witnesses
title: "L5183: Finite height failures and content gains for coupled forms"
desc: "Exact adjacent and pre-coupled forms refute uniform positive-margin claims; free coefficients and ternary saturation give a finite improvement only."
tags: []
sources: []
id: L5183
statement: "Let q=2/3, Q=q^4, u=2048q^20, x=u^2q, v=qu and H=T_Q(x)+v T_Q(q^2x), where T_Q(X)=sum_(t>=0)Q^(t(t-1)/2)X^t in Q_2. The adjacent degree11,12 type-I construction specified in the proof yields a positive primitive integer form AH-B with maximum-coordinate bit height4126 and exact valuation4079. The pre-coupled construction at m=n=16 yields sum bit height6982 and valuation6735. Thus neither specified family has positive primitive margin at every degree. The specified free-coefficient span at n=m=16,e=1 has precision6355 and a positive candidate of sum bit height5533; saturation at3 improves its margin from822 to840. These are finite witnesses, not asymptotic bounds or optima over all positive forms."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:44:44Z
---

# L5183: Finite height failures and content gains for coupled forms

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5183_coupled_form_height_witnesses/_proof|_proof]]: Exact adjacent and pre-coupled forms refute uniform positive-margin claims; free coefficients and ternary saturation give a finite improvement only.

***

Let q=2/3, Q=q^4, u=2048q^20, x=u^2q, v=qu and H=T_Q(x)+v T_Q(q^2x), where T_Q(X)=sum_(t>=0)Q^(t(t-1)/2)X^t in Q_2. The adjacent degree11,12 type-I construction specified in the proof yields a positive primitive integer form AH-B with maximum-coordinate bit height4126 and exact valuation4079. The pre-coupled construction at m=n=16 yields sum bit height6982 and valuation6735. Thus neither specified family has positive primitive margin at every degree. The specified free-coefficient span at n=m=16,e=1 has precision6355 and a positive candidate of sum bit height5533; saturation at3 improves its margin from822 to840. These are finite witnesses, not asymptotic bounds or optima over all positive forms.

The constructions and exact arithmetic conventions are specified in full below. [[theory/models_computation/sparse_transport/L5180_positive_forms_original_source/_index|L5180 explains how a successful unbounded positive margin would transfer to the original integer]]; it is contextual and is not a premise of the finite computations.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. The finite calculations and exact
witnesses are checked by [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/_index|the continuation evidence]].
Its computations do not replace the universal mathematical arguments.
From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its remaining
application gap is described in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/positive_forms|the source transport continuation]].
No all-source occupation bound or convergence theorem is claimed.
