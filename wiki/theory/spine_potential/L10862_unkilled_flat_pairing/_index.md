---
name: theory/spine_potential/L10862_unkilled_flat_pairing
desc: "A positive flat charge cannot be paid by a killed future state after the original head has already exited."
tags: []
sources: []
id: L10862
statement: |
  For the positive shortcut map, let R(x)=T^max(1,floor(log_2 x))(x),
  gamma(z)=min{g>=1:R^g(z)<=z/2}, with infinity allowed, r=49/80,
  Psi_g(z)=1_(g<gamma(z))*(R^g(z)/z)^r, and
  h(x)=max((R^2(x)/x)^r-4/5,0). For every positive integer z
  and every g>=0, Psi_g(z)*h(R^g(z))<=Psi_(g+2)(z).
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:33:51Z
---

# theory/spine_potential/L10862_unkilled_flat_pairing

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10862_unkilled_flat_pairing/_refutation|_refutation]]: An exact first exit followed by a rebound defeats the un-killed flat pairing.

***

**Standing.** Refuted, author tier 0. The exact counterexample and reproducible checks have no independent examination.

The [_refutation.md](_refutation.md) gives the exact counterexample. This scoped failure does not refute the fixed-source Green construction or an estimate with a source-paid additive allowance.

**Significance.** [[research/spine_potential/late_source_green/finite_horizon/_index|The finite-horizon source argument explains the consumer and remaining arithmetic gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/finite_horizon/evidence/_index|the exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/finite_horizon/evidence/main.py
```

Finite diagnostics prove no uniform estimate and confer no independent tier.

## Roadmap

The displayed statement is refuted; no proof obligation remains for this refutation. The linked research preserves the valid repair and its open estimate.
