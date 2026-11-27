---
name: theory/models_computation/moving_scale_hubs/L5417_boxed_floor_slack
title: "A certified strict increase of the boxed predecessor exponent"
desc: "Strict rational slack in the retained 54-class certificate permits exponent 20993/32768 with half the retained root constant."
id: "L5417"
statement: "Let T(n)=n/2 for even n and (3n+1)/2 for odd n, c=236623599/222935164968095780060, and theta'=20993/32768. For every positive b=2 mod 3 and every real X>=64b, at least (c/2)(X/b)^theta' distinct positive integers have a T-path to b contained in [1,X]."
status: "proved"
tier: 0
depends_on: ["L149", "L5400"]
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T21:08:04Z
---

# A certified strict increase of the boxed predecessor exponent

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5417_boxed_floor_slack/_proof|_proof]]: Exact argument, quantifiers, and limitations for the claim.

***

This is a finite rational perturbation of an existing author-recorded
certificate, with the same box and root quantifiers. It inherits that
certificate's standing; it is not an independent audit or a new qualified
literature interface.

**Dependency roles.**
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|The 54-class construction]]
supplies its exact vector, retardations, class rows and feasible-certificate
induction. [[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|The boxed root conversion]]
supplies the fertile non-cycle seed and compression to the shortcut map.
The new row inequalities are replayed separately from those source claims.

The gain \(1/32768\) has a specific use: the
[[theory/models_computation/moving_scale_hubs/L5421_root_transfer_records/_index|root-transfer argument]]
can extract a polynomial record consequence even from a little-o upper
estimate normalized at the previous exponent.

## How to verify

The proof is in [_proof.md](_proof.md). The
[[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
recomputes the finite witnesses and exact arithmetic. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

The computations do not establish an asymptotic upper bound or an independent
verification tier.

## Roadmap

No mathematical obligation remains in the stated reduction. It is
author-recorded, tier 0; independent verification is not claimed.
