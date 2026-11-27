---
name: theory/models_computation/moving_scale_hubs/L5403_short_horizon_survival
title: "Short parity horizons leave linearly many unfinished starts"
desc: "Short parity horizons leave linearly many unfinished starts."
id: L5403
statement: "For the shortcut 3x+1 map, A=2^k with k>=2, 0<epsilon<1, d=A^epsilon and integer 0<=h<=k-2 satisfying A/(4*2^h)>=d, stop each positive n<A at its first value >=A, value <d or repeated value. The number S_A(h) not stopped by time h is at least A/8-h/16-sum_(j=1)^h j*2^j. Consequently for fixed 0<kappa<1-epsilon and h=floor(kappa*k), S_A(h)>=(1/8-o(1))*A."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# Short parity horizons leave linearly many unfinished starts

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5403_short_horizon_survival/_proof|_proof]]: Exact argument and scope for the claim.

***

Stopping at a low initial value occurs at time zero. Repetition
means a repetition in that start's own path. The estimate includes this
cycle detection. It obstructs a sublinear bound on the unfinished set
at the short horizon, not all finite-horizon methods.


**Standing.** Author-recorded, tier 0. No independent whole-statement review or formal verification is claimed.

## How to verify

Read [_proof.md](_proof.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
