---
name: theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum
title: "Scalar pooled credit equals the complete potential maximum"
desc: "Stage-causal scalar accounting removes repeated variation charges but leaves an explicit complete maximal bound open."
id: "L5447"
statement: "For the complete adaptive schedule of L5444, let Q_j include frozen upper-exit potential and let Q_1 be the potential after its first block. With zero initial credit and all same-stage net savings available before charges, the least cumulative unpaid scalar charge is A(R)=max_{j>=1}(Q_j-Q_1)_+. It obeys R^(3/4)N(R,R^3)<=Q_1+A(R) and A(R)<=D_hi(R)+2R^(27/20). Therefore cofinal A(R)=o(R^(45/32)) on dyadic R implies boundedness, while eventual A(R)=O(R^(11/8)) implies M(n)=O(n^63)."
status: "proved"
tier: 0
depends_on: ["L5440", "L5442", "L5443", "L5444"]
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T09:15:07Z
---

# Scalar pooled credit equals the complete potential maximum

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_proof|_proof]]: Stage-causal scalar accounting removes repeated variation charges but leaves an explicit complete maximal bound open.

***

Use the ordinary shortcut map and the exact source, stopping and extraction
rules of [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|the adaptive schedule]].
All maxima include every stage through absorption. This accounting permits
credit transfer between sources; it makes no assertion about schemes that
forbid such transfer.

**Dependency roles.** [[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_index|Cell contraction]]
pays each extracted cell's net change, and
[[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_index|the complete low-endpoint bound]]
pays the low residual. [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|The fixed-root consumer]]
turns a maximal upper estimate into boundedness or an eventual record bound.

The [[research/models_computation/moving_scale_hubs/maximal_potential|maximal-potential sketch]]
retains the open arithmetic estimate and the distinction between cofinal and
eventual hypotheses. Neither conservation nor this optimal scalar accounting
proves that estimate, and neither is an impossibility theorem for it.


The complete argument is in [[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
reconstructs the declared finite witnesses and exact enclosures. Run:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --maximal-only
~~~

The infinite implication is a prose argument. Finite tests establish no
asymptotic upper estimate.

## Roadmap

Author-recorded at tier 0; no independent verification or proof of boundedness
is claimed. [[theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound/_index|The complete maximal supplier]] remains open.
