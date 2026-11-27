---
name: theory/spine_potential/L8934_two_renewal_source_bound
desc: "Summable source-band bounds for two complete renewal segments."
tags: []
sources: []
id: L8934
statement: |
  With the size renewal and fixed source weight of L8933, the complete ordinary Green cost before the second renewal is summable over all positive sources. More precisely, for B_k=[2^k,2^(k+1)), k>=1, its weighted band cost is at most 4/(b0-1)*((3/4)^(1/4))^k + D0*Cp^(2/3)/(b0-1)*(24/25)^k, where b0=(3/2)^(1/4), D0=b0^(log_2 3), and Cp=4/(3-2^(3/2)). Also sum_m v(m)L_2(m) is finite.
status: proved
tier: 0
depends_on: [L8933]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:55:28Z
---

# theory/spine_potential/L8934_two_renewal_source_bound

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8934_two_renewal_source_bound/_proof|_proof]]: Proof of L8934: Summable source-band bounds for two complete renewal segments.

***

With the size renewal and fixed source weight of L8933, the complete ordinary Green cost before the second renewal is summable over all positive sources. More precisely, for B_k=[2^k,2^(k+1)), k>=1, its weighted band cost is at most 4/(b0-1)*((3/4)^(1/4))^k + D0*Cp^(2/3)/(b0-1)*(24/25)^k, where b0=(3/2)^(1/4), D0=b0^(log_2 3), and Cp=4/(3-2^(3/2)). Also sum_m v(m)L_2(m) is finite.

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
verification or Lean warrant is asserted.

## Verification

Read the complete argument and the
[[research/spine_potential/late_source_green/evidence/_index|evidence contract, which distinguishes exact certificates from finite probes]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/evidence/main.py
```

The finite tests support the specified calculations; the analytic argument
carries every universal quantifier.

## Roadmap

No mathematical obligation remains for the stated scoped result. Its role and
limits in the unresolved no-divergence argument are recorded in the
[[research/spine_potential/late_source_green/_index|source-paid Green sketch]].
