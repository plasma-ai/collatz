---
name: theory/models_computation/weak_proper_interpretations/L5321_triangular_dominance_counterexample
desc: "A positive upper-triangular carry-weak series can have a commutator at its full exponential order."
tags: []
sources: []
id: L5321
statement: |
  For ordinary word evaluation alpha M_w beta with F=T=diag(2,1), Q_0=Q_1=Q_2=((3,1),(0,1)), alpha=(1,0), beta=(1,1)^T, every contextual A-rule of L5300 is weak. Nevertheless, writing S_b=F+T and S_q=Q_0+Q_1+Q_2, one has alpha F^k[S_b,S_q]beta=6*2^k. Thus simultaneous triangularity and carry weakness do not force a lower-order commutator or equality of the dominant carry differences.
status: proved
tier: 0
depends_on: ["L5300"]
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5321_triangular_dominance_counterexample

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Proof and exact failure boundary

**Dependency roles.** [[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|L5300 specifies the six A-rules]].
Use ordinary products M_w=M_(w_1)...M_(w_n), with the displayed row and
column readout. Since F=T and all Q_d=Q, each A difference is

    FQ-QF=E_12.

Every context product is nonnegative, as are alpha and beta. Hence each
scalar contextual carry difference is nonnegative. But S_b=2F, S_q=3Q,
so [S_b,S_q]=6E_12 and the asserted scalar value is exactly 6*2^k.
For comparison alpha F^k beta=2^k, so the commutator has full exponential
order in this same context.

This example fails the boundary rule L1->Lff in suffix f:
alpha QF beta=7 while alpha F^3 beta=8. It also fails terminal odd D
in the empty prefix: alpha T beta=2<4=alpha Q beta. It is therefore
not a weak interpretation for the whole system. The conjectured exclusion
of arbitrary triangular weak proper series remains open; only the
automatic dominant-order inference is refuted.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
