---
name: theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification
title: "One largest-packet factor does not bound post-dip forks"
desc: "Actual first-low odd packets give an aggregate counterexample to constant-one linear amplification."
id: "L5437"
statement: "For every dyadic A and 4K(A)<=R<=A/4, form the exiting S_A^- first-low odd packets with original odd ages at most K(A), as defined in the refutation. Let Pmax be their largest mass, V_unit their ordered proper-fork mass, and V_weight the corresponding remaining-clock weighted mass. Then V_weight<=Pmax V_unit."
status: "refuted"
tier: 0
depends_on: ["L5429"]
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T22:21:40Z
---

# One largest-packet factor does not bound post-dip forks

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_clocked|_clocked]]: An ordinary-clock analogue of the packet-collapse failure retains exact ages and still requires quadratic source weights.

[[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_refutation|_refutation]]: Actual first-low odd packets give an aggregate counterexample to constant-one linear amplification.

[[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_schur|_schur]]: Positive diagonal Schur weights retain original packet squares but cannot reduce the row coefficient below a group of identical visit signatures.

***

The [[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|finite-arm fork definition]]
is used with actual selected endpoints, exact ages and complete upper labels.
At \(A=32768,R=2144,K=487\), the full packet population gives
\(V_{\rm unit}=1/256\), \(V_{\rm weight}=9/128\), and
\(P_{\max}=12\), so the asserted inequality fails.

This refutes the stated constant-one aggregate inequality. It does not
refute estimates with a larger constant or an additional power loss.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_refutation|_refutation.md]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the exact finite certificates and counterexamples. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite graph checks do not establish an asymptotic upper estimate.

## Roadmap

The [packet Gram companion](_schur.md) gives a valid quadratic majorant and
shows why positive diagonal row weights cannot separate identical annular
futures. It retains original masses and does not supply a uniform upper bound.

The argument is author-recorded at tier 0; no independent verification is claimed.

The [[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_clocked|ordinary-clock packet analogue]] keeps exact dip ages and still refutes the displayed linear amplification of squared population energy. It uses a distinct statistic and remains author-recorded.
