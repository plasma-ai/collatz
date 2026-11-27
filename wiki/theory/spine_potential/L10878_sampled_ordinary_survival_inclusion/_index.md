---
name: theory/spine_potential/L10878_sampled_ordinary_survival_inclusion
desc: "A surviving sampled window can already have crossed the original half threshold at its first ordinary step."
tags: []
sources: []
id: L10878
statement: |
  Let T be the positive shortcut Collatz map. For every positive integer
  z>=4, with ell(z)=floor(log_2 z) and
  R(z)=T^ell(z)(z), the inequality R(z)>z/2 implies
  T^t(z)>z/2 for every 1<=t<=ell(z).
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10878_sampled_ordinary_survival_inclusion

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10878_sampled_ordinary_survival_inclusion/_refutation|_refutation]]: Author argument for L10878 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_refutation.md](_refutation.md).

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
