---
name: theory/spine_potential/L8941_same_time_lift_charge_failure
desc: "All matching binary lifts together have vanishing initial price relative to a fixed source."
tags: []
sources: []
id: L8941
statement: |
  Fix a positive integer m and put v(x)=2^v_3(x+1)/(x+1)^(5/4), theta=log_3 2. For N=2^t>m, the infinite lift price B_t(m)=sum_(q>=1)v(m+qN) is at most 2*N^(-5/4)/(1-2^(-1/4)) + 2^theta*N^(theta-5/4)/(1-2^(theta-5/4)). Hence B_t(m)/v(m) tends to zero, although every lift has the same first-t coefficient as m. No uniformly bounded positive charge from these same-time matched lift terms pays the fixed-source term.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:55:28Z
---

# theory/spine_potential/L8941_same_time_lift_charge_failure

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8941_same_time_lift_charge_failure/_proof|_proof]]: Proof of L8941: All matching binary lifts together have vanishing initial price relative to a fixed source.

***

Fix a positive integer m and put v(x)=2^v_3(x+1)/(x+1)^(5/4), theta=log_3 2. For N=2^t>m, the infinite lift price B_t(m)=sum_(q>=1)v(m+qN) is at most 2*N^(-5/4)/(1-2^(-1/4)) + 2^theta*N^(theta-5/4)/(1-2^(theta-5/4)). Hence B_t(m)/v(m) tends to zero, although every lift has the same first-t coefficient as m. No uniformly bounded positive charge from these same-time matched lift terms pays the fixed-source term.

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
