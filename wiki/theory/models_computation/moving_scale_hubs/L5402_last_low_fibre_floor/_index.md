---
name: theory/models_computation/moving_scale_hubs/L5402_last_low_fibre_floor
title: "A power floor for each last-low fibre is false"
desc: "A power floor for each last-low fibre is false."
id: L5402
statement: "With T the shortcut 3x+1 map, epsilon=log_3(2), theta=41/64 and c=236623599/222935164968095780060, every nonperiodic target a and every m<a^epsilon which reaches a with all later values before that hit at least a^epsilon satisfy P_m(a)>=c(a/(2 ceil(a^epsilon)))^theta."
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# A power floor for each last-low fibre is false

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5402_last_low_fibre_floor/_refutation|_refutation]]: Exact argument and scope for the claim.

***

The statement concerns each last-low predecessor fibre separately.
It is refuted inside the nonperiodic domain by
\(m=2^{160}-1\), \(a=3^{160}-1\). The complete target tail reaches
\(1\) in \(1143\) shortcut steps; the finite evidence checks it.
This does not refute a lower bound on the entire post-dip sum.


**Standing.** Author-recorded, tier 0. No independent whole-statement review or formal verification is claimed.

## How to verify

Read [_refutation.md](_refutation.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
