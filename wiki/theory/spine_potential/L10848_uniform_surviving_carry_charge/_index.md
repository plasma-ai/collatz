---
name: theory/spine_potential/L10848_uniform_surviving_carry_charge
desc: "The positive carry charge is not uniformly coercive on surviving sampled windows."
tags: []
sources: []
id: L10848
statement: |
  Use R, sigma and C_R from L10844. There exists epsilon>0 such that
  1-C_R(x)^(-sigma)>=epsilon for all positive integers z,x with
  x>z/2 and R(x)>z/2.
status: refuted
tier: 0
depends_on: [L10844]
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:41:00Z
---

# theory/spine_potential/L10848_uniform_surviving_carry_charge

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10848_uniform_surviving_carry_charge/_refutation|_refutation]]: The positive carry charge is not uniformly coercive on surviving sampled windows.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

**Dependency roles.** [[theory/spine_potential/L10844_killed_head_charge_identities/_index|L10844 supplies the threshold-labelled transfer and charge definitions]].

The [complete argument](_refutation.md) records the scope and witnesses.

**Significance.** The [[research/spine_potential/late_source_green/sampled_heads/_index|sampled-head construction]] explains
the conditional route to L529 and the exact original-source correlation gap.

**How to verify.** Read the mathematical argument and the
[[research/spine_potential/late_source_green/sampled_heads/evidence/_index|evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/sampled_heads/evidence/main.py
```

Finite checks and floating diagnostics confer no independent tier or uniform estimate.

## Roadmap

The stated result is closed at author scope. The linked research sketch retains the complete late-head gap.
