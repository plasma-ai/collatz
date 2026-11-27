---
name: theory/spine_potential/L10845_sampled_late_head_summability
desc: "The complete incoming law is paid, but its original-correlated head cost after age two remains open."
tags: []
sources: []
id: L10845
statement: |
  For the fixed positive original-source law b of L10843,
  sum_z b(z)sum_(3<=g<gamma(z))lambda_tau_g(z)^sigma < infinity.
  All ancestors and all actual future samples, including terminal cycle tails,
  are retained. No source cutoff or renewed residue law is substituted.
status: open
depends_on: [L10843, L10835]
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:41:00Z
---

# theory/spine_potential/L10845_sampled_late_head_summability

[[theory/spine_potential/_index|..]]

***

**Standing.** Open; no uniform estimate is proved.

**Dependency roles.** [[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|L10843 supplies the fixed incoming law and exact head renewal]]; [[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|L10835 supplies the diagonal definitions and consumer]].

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
