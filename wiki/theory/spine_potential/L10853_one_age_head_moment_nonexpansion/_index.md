---
name: theory/spine_potential/L10853_one_age_head_moment_nonexpansion
desc: "One-age nonexpansion fails at low moments by exact complete-band witnesses and at the eighth moment by the all-odd family."
tags: []
sources: []
id: L10853
statement: |
  For each q in {3/2,2,8}, with sigma=7/20, fixed source weight
  w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), actual half-head gamma,
  and V_(H,g,q)=sum_(z in B_H)w(z)1_(g<gamma(z))*lambda_tau_g(z)^(sigma*q),
  one has V_(H,g+1,q)<=V_(H,g,q) for every H>=12 and g>=0.
status: refuted
tier: 0
depends_on: [L10851]
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:22:06Z
---

# theory/spine_potential/L10853_one_age_head_moment_nonexpansion

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10853_one_age_head_moment_nonexpansion/_refutation|_refutation]]: One-age nonexpansion fails at low moments by exact complete-band witnesses and at the eighth moment by the all-odd family. Complete argument.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

The low-moment witnesses concern the cutoff H>=12. The eighth-moment failure persists after every finite cutoff. No HEAD bound is refuted.

**Dependency roles.** [[theory/spine_potential/L10851_head_moment_decoupling/_index|L10851 supplies the explicit source-band bound used for the all-odd family]].

The [complete argument](_refutation.md) gives the proof and its scope.

**Significance.** [[research/spine_potential/late_source_green/source_moments/_index|The original-source moment sketch]] explains how this statement changes the route to L529.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/source_moments/evidence/_index|exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py
```

The finite diagnostics prove no uniform source estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked sketch retains the unresolved complete-source estimate.
