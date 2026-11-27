---
name: theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer
title: "Boundedness from the complete adaptive-cell residual budget"
desc: "Contracting arithmetic cells and the paid low-endpoint contribution leave an explicit nonnegative residual sufficient for boundedness."
id: "L5444"
statement: "For R=2^k, k>=1, H=R^3, B=2^floor(k/4), use the deterministic adaptive-cell schedule defined in the proof after a first free k-step block on unit sources 1<=n<R. Let h_j(v) be its residual integer mass at v>B before the residual own-length block, and F_j(v) its capped stopped endpoint. Put D_hi(R)=sum_(j>=1,v>B) h_j(v)(F_j(v)^(1/4)-v^(1/4))_+. Then R^(3/4)N(R,R^3)<=R^(5/4)+2R^(27/20)+D_hi(R). Consequently a cofinal D_hi=o(R^(45/32)) on dyadic R implies boundedness; eventual D_hi=O(R^(11/8)) implies N(R,R^3)=O(R^(5/8)) and M(n)=O(n^63)."
status: "proved"
tier: 0
depends_on: ["L5440", "L5442", "L5443"]
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T04:00:45Z
---

# Boundedness from the complete adaptive-cell residual budget

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_proof|_proof]]: Contracting arithmetic cells and the paid low-endpoint contribution leave an explicit nonnegative residual sufficient for boundedness.

***

[[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_index|Arithmetic-cell contraction]] pays the extracted common weights; [[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_index|the complete low-endpoint argument]] pays all low residual blocks. [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|The distinct-climber consumer]] supplies the contradiction to an unbounded orbit.

The [[theory/models_computation/moving_scale_hubs/L5445_adaptive_residual_bound/_index|residual power estimate]] is open. The definition of
\(D_{\rm hi}\) includes every later residual stage, including packets that
contract first and climb later. Neither cell extraction nor source merging
discards any original integer source.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the finite
paths, arithmetic cells and complete weighted cohorts. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --transport-only
~~~

Finite checks do not prove an asymptotic upper estimate or independent standing.

## Roadmap

The argument is author-recorded at tier 0, without independent verification. No proof of boundedness is claimed.
