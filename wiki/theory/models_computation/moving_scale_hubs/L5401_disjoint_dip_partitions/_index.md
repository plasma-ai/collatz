---
name: theory/models_computation/moving_scale_hubs/L5401_disjoint_dip_partitions
title: "Disjoint first-dip and last-dip hitting partitions"
desc: "Disjoint first-dip and last-dip hitting partitions."
id: L5401
statement: "For a nonperiodic positive integer target a under the shortcut 3x+1 map and an integer 2<=D<a, define E(a)=#{n<=a:n eventually reaches a}, H_D(a) as its no-dip-before-first-hit part, L_D(a) as low m<D whose path to a has no later low value, and Q_m(a;D) as starts n<=a whose first value below D is m. Then E(a)=H_D(a)+sum_(m in L_D(a))P_m(a)=H_D(a)+sum_(m<D,m reaches a)Q_m(a;D). A non-singleton first-low fibre has ceil(D/2)<=m<D."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# Disjoint first-dip and last-dip hitting partitions

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5401_disjoint_dip_partitions/_proof|_proof]]: Exact argument and scope for the claim.

***

All counts are of positive initial integers, with first-hit time zero
allowed. Write \(P_m(a)=\#\{n\le a:n\to m\}\). The low part of the
last-dip partition consists of complete predecessor sets; the low part
of the first-dip partition consists of first-entry sets. They are
different objects. Nonperiodic means that \(a\) lies on no cycle.


**Standing.** Author-recorded, tier 0. No independent whole-statement review or formal verification is claimed.

## How to verify

Read [_proof.md](_proof.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
