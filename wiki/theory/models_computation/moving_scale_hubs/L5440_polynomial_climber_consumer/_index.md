---
name: theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer
title: "A complete polynomial-climber criterion for boundedness"
desc: "The boxed predecessor floor gives a lower count for every finite height; a cofinal upper count would imply boundedness."
id: "L5440"
statement: "Let T be the positive integer shortcut 3x+1 map, theta=21/32, and N(R,H)=#{1<=u<R: T^t(u)>=H for some t>=0}. If a fertile odd integer w has an unbounded orbit, then N(R,H)>=2^(-46-theta)(R/w)^theta for every R>=128w and every finite H. Consequently, for any fixed kappa>1, a cofinal N(R,ceil(R^kappa))=o(R^theta) along dyadic R implies that every orbit is bounded. If 0<=beta<theta and N(R,ceil(R^kappa))=O(R^beta) eventually on dyadic R, then the full shortcut record satisfies M(n)=O(n^(kappa theta/(theta-beta)))."
status: "proved"
tier: 0
lean: Collatz.L5440.claim
depends_on: ["L5432", "L149", "L5428", "L5412", "L5416", "L40", "L52", "L5405", "L5413"]
created: "2026-10-27T03:37:00Z"
updated: 2026-11-24T18:27:42Z
---

# A complete polynomial-climber criterion for boundedness

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_proof|_proof]]: The boxed predecessor floor gives a lower count for every finite height; a cofinal upper count would imply boundedness.

***

The [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|uniform boxed predecessor floor]]
supplies distinct ordinary predecessors, with its author-recorded standing.
Taking its box cutoff to be \(R/2\) preserves the strict source cutoff \(u<R\).
The count concerns complete eventual hits, with no prescribed future horizon.

The [[research/models_computation/moving_scale_hubs/complete_climbers|whole-target sketch]]
separates the finite-time estimate from the remaining complete weighted future.
No converse or strictly weaker classification of an upper supplier is asserted.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the finite
paths, arithmetic cells and complete weighted cohorts. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --transport-only
~~~

Finite checks do not prove an asymptotic upper estimate or independent standing.

## Roadmap

The argument is author-recorded at tier 0, without independent verification. No proof of boundedness is claimed.

**Standing.** The declaration named in the `lean:` field, `Collatz.L5440.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean declaration of
L5432, and through it those of L149 and L5428 and, beneath them, L40, L52,
L5405, L5412, L5413 and L5416. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the card
stays author-recorded (tier 0).
