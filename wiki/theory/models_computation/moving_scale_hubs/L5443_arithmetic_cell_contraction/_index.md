---
name: theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction
title: "Exact quarter-power contraction on arithmetic cells"
desc: "A fixed upper virtual start couples all words of an odd-spaced integer cell, giving a deterministic contraction with explicit hypotheses."
id: "L5443"
statement: "For either shortcut map T(n)=(3n+c)/2 on odd n and n/2 on even n, c=1 or -1, let H>=3 be an integer, b>=1, a>=2, M>=1 odd, and W=a+M(2^b-1)<H. On C={a+Mj:0<=j<2^b}, let F(n) be the value after b steps stopped at first upper hit or first visit to its internal cycle minimum, with upper values capped at H and killed cycle values set to 0. Then sum_(n in C) F(n)^(1/4)<=2^b W^(1/4). If 3^b(W+1)<2^b(H+1), the upper bound improves to 2^b(493/500)^b W^(1/4). In particular, under this condition and (493/500)^(4b) W<=a, any common nonnegative integer mass on C has nonpositive aggregate quarter-power change."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T04:00:45Z
---

# Exact quarter-power contraction on arithmetic cells

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_proof|_proof]]: A fixed upper virtual start couples all words of an odd-spaced integer cell, giving a deterministic contraction with explicit hypotheses.

***

This is averaging over a complete finite set of actual integers.
Odd spacing supplies exactly \(b\) fresh parity bits; it does not supply
longer independent continuations. The common mass must be present at every
cell point. The [[research/models_computation/moving_scale_hubs/cell_transport|adaptive residual construction]]
extracts that mass and leaves the uncovered weight explicitly unpaid.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the finite
paths, arithmetic cells and complete weighted cohorts. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --transport-only
~~~

Finite checks do not prove an asymptotic upper estimate or independent standing.

## Roadmap

The argument is author-recorded at tier 0, without independent verification. No proof of boundedness is claimed.
