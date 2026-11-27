---
name: theory/spine_potential/L10846_independent_record_survival
desc: "The literal independent renewal of exceptional-source counts fails already in the band from 16 to 31."
tags: []
sources: []
id: L10846
statement: |
  Use the positive shortcut windows R of L10835. For H>=1 and k>=1 let
  N_H(k)=#{z in [2^H,2^(H+1)):R^j(z)>=z for every 1<=j<=k}.
  For every H>=1 and k>=1, N_H(k)<=N_H(1)^k/2^((k-1)H).
status: refuted
tier: 0
depends_on: [L10835]
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:41:00Z
---

# theory/spine_potential/L10846_independent_record_survival

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10846_independent_record_survival/_refutation|_refutation]]: The literal independent renewal of exceptional-source counts fails already in the band from 16 to 31.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

**Dependency roles.** [[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|L10835 supplies the diagonal definitions and consumer]].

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
