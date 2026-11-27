---
name: theory/spine_potential/L10857_guarded_moment_profile_contraction
desc: "At the reduced moment exponent the odd predecessor contracts, but exact even-predecessor spikes still defeat scalar source-profile propagation."
tags: []
sources: []
id: L10857
statement: |
  Put r=49/80, w(x)=2^((7/5)v_3(x+1))/(x+1)^(7/4), and
  (P_r f)(x)=2^(-r)f(2x)+1_(x=2 mod3)*(3/2)^r*f((2x-1)/3).
  For every positive integer x, (P_r w)(x)<=w(x).
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:22:06Z
---

# theory/spine_potential/L10857_guarded_moment_profile_contraction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10857_guarded_moment_profile_contraction/_refutation|_refutation]]: At the reduced moment exponent the odd predecessor contracts, but exact even-predecessor spikes still defeat scalar source-profile propagation. Complete argument.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

This refutes one scalar-profile propagation proposal. The original-source, threshold-labelled defect budget remains open.

The [complete argument](_refutation.md) gives the proof and its scope.

**Significance.** [[research/spine_potential/late_source_green/source_moments/_index|The original-source moment sketch]] explains how this statement changes the route to L529.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/source_moments/evidence/_index|exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py
```

The finite diagnostics prove no uniform source estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked sketch retains the unresolved complete-source estimate.
