---
name: theory/spine_potential/L10847_half_reset_contraction_cone
desc: "A half-reset can send an immediately killed head law to an expanding all-odd head."
tags: []
sources: []
id: L10847
statement: |
  Use gamma,L,R,sigma from L10843 and Q a(z)=sum_(L(m)=z)
  lambda_tau_gamma(m)(m)^sigma a(m), with no term from a head without exit.
  For a nonnegative finite root law a define
  U_(H,g)(a)=sum_(z in B_H,g<gamma(z))a(z)lambda_tau_g(z)^sigma.
  Whenever U_(H,g+1)(a)<=(4/5)U_(H,g)(a) for every H>=12 and g>=0,
  the same inequalities hold with a replaced by Q a.
status: refuted
tier: 0
depends_on: [L10843]
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:41:00Z
---

# theory/spine_potential/L10847_half_reset_contraction_cone

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10847_half_reset_contraction_cone/_refutation|_refutation]]: A half-reset can send an immediately killed head law to an expanding all-odd head.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

**Dependency roles.** [[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|L10843 supplies the fixed incoming law and exact head renewal]].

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
