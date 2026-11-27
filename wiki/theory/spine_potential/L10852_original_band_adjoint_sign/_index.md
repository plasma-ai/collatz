---
name: theory/spine_potential/L10852_original_band_adjoint_sign
desc: "Complete original bands can make strictly positive incoming adjoint contributions despite all signed compensation."
tags: []
sources: []
id: L10852
statement: |
  With the original-band incoming law b_K of L10843, let
  d_(H,g)(z)=1_(z in B_H)[p_(g+1)(z)-(4/5)p_g(z)], where
  p_g(z)=1_(g<gamma(z))lambda_tau_g(z)^(7/20).
  For all H>=12, K>H and g>=0, the complete original-band pairing
  sum_z b_K(z)d_(H,g)(z) is nonpositive.
status: refuted
tier: 0
depends_on: [L10843]
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:22:06Z
---

# theory/spine_potential/L10852_original_band_adjoint_sign

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10852_original_band_adjoint_sign/_refutation|_refutation]]: Complete original bands can make strictly positive incoming adjoint contributions despite all signed compensation. Complete argument.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

The exact counterexamples have (K,H,g)=(14,12,3) and (13,12,4). The complete sum across original bands remains open.

**Dependency roles.** [[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|L10843 defines the complete original-band reset law]].

The [complete argument](_refutation.md) gives the proof and its scope.

**Significance.** [[research/spine_potential/late_source_green/source_moments/_index|The original-source moment sketch]] explains how this statement changes the route to L529.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/source_moments/evidence/_index|exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py
```

The finite diagnostics prove no uniform source estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked sketch retains the unresolved complete-source estimate.
