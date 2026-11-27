---
name: theory/spine_potential/L10850_all_band_head_nonexpansion
desc: "At one exact head age both surviving sources in the band from 16 to 31 expand."
tags: []
sources: []
id: L10850
statement: |
  For the complete fixed b and U_(H,g) of L10843 and L10844,
  U_(H,g+1)<=U_(H,g) for every H>=0 and g>=0.
status: refuted
tier: 0
depends_on: [L10843, L10844]
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:41:00Z
---

# theory/spine_potential/L10850_all_band_head_nonexpansion

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10850_all_band_head_nonexpansion/_refutation|_refutation]]: At one exact head age both surviving sources in the band from 16 to 31 expand.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

**Dependency roles.** [[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|L10843 supplies the fixed incoming law and exact head renewal]]; [[theory/spine_potential/L10844_killed_head_charge_identities/_index|L10844 supplies the threshold-labelled transfer and charge definitions]].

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
