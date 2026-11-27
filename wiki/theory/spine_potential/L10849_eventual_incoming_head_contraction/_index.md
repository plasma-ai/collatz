---
name: theory/spine_potential/L10849_eventual_incoming_head_contraction
desc: "Contraction beyond the finite core for the complete fixed incoming law is a surviving sufficient estimate."
tags: []
sources: []
id: L10849
statement: |
  For the complete fixed b and U_(H,g) of L10843 and L10844,
  U_(H,g+1)<=(4/5)U_(H,g) for every H>=12 and every g>=0.
  The law b includes every positive original integer and its original price.
status: open
depends_on: [L10843, L10844]
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:41:00Z
---

# theory/spine_potential/L10849_eventual_incoming_head_contraction

[[theory/spine_potential/_index|..]]

***

**Standing.** Open; no uniform estimate is proved.

**Dependency roles.** [[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|L10843 supplies the fixed incoming law and exact head renewal]]; [[theory/spine_potential/L10844_killed_head_charge_identities/_index|L10844 supplies the threshold-labelled transfer and charge definitions]].

**Significance.** The [[research/spine_potential/late_source_green/sampled_heads/_index|sampled-head construction]] explains
the conditional route to L529 and the exact original-source correlation gap.

**How to verify.** Read the mathematical argument and the
[[research/spine_potential/late_source_green/sampled_heads/evidence/_index|evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/sampled_heads/evidence/main.py
```

Finite checks and floating diagnostics confer no independent tier or uniform estimate.

## Roadmap

The fixed-law estimate remains open. Control actual ancestor and surviving-head correlations; source marginals alone do not supply this bound.
