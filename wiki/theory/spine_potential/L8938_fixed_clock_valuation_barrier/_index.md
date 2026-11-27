---
name: theory/spine_potential/L8938_fixed_clock_valuation_barrier
desc: "Every fixed ordinary or accelerated odd clock has unbounded fixed-profile ratios."
tags: []
sources: []
id: L8938
statement: |
  Let v(m)=2^v_3(m+1)/(m+1)^(5/4). For every fixed t>=1, the actual shortcut time-t transfer P_s^t with s=1/4 has sup_(y>=3)(P_s^t v)(y)/v(y)=infinity. For every fixed n>=1 the analogous transfer of n accelerated odd Collatz steps on odd positive sources also has unbounded exterior ratio. A single actual positive source suffices in each case.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:55:28Z
---

# theory/spine_potential/L8938_fixed_clock_valuation_barrier

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8938_fixed_clock_valuation_barrier/_proof|_proof]]: Proof of L8938: Every fixed ordinary or accelerated odd clock has unbounded fixed-profile ratios.

***

Let v(m)=2^v_3(m+1)/(m+1)^(5/4). For every fixed t>=1, the actual shortcut time-t transfer P_s^t with s=1/4 has sup_(y>=3)(P_s^t v)(y)/v(y)=infinity. For every fixed n>=1 the analogous transfer of n accelerated odd Collatz steps on odd positive sources also has unbounded exterior ratio. A single actual positive source suffices in each case.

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
