---
name: theory/spine_potential/L10856_geometric_age_forces_convergence
desc: "Fixed geometric age imposes a convergence demand: finite geometric head energy beyond the checked core implies full Collatz."
tags: []
sources: []
id: L10856
statement: |
  For the positive shortcut map and original half-head notation,
  let w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), eta=21/20,
  V_(H,g)=sum_(z in B_H)w(z)*1_(g<gamma(z))*lambda_tau_g(z)^(7/10).
  If sum_(g>=0)eta^g*V_(H,g)<infinity for every H>=12, then every
  positive integer reaches 1. In particular the same conclusion follows
  if sum_(g>=0)eta^g*max(V_(H,g+2)-(4/5)*V_(H,g),0)<infinity
  for every H>=12.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:22:06Z
---

# theory/spine_potential/L10856_geometric_age_forces_convergence

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10856_geometric_age_forces_convergence/_proof|_proof]]: Fixed geometric age imposes a convergence demand: finite geometric head energy beyond the checked core implies full Collatz. Complete argument.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

This is stronger in conclusion than eventual periodicity. Neither the geometric-energy premise nor full Collatz is established here.

The [complete argument](_proof.md) gives the proof and its scope.

**Significance.** [[research/spine_potential/late_source_green/source_moments/_index|The original-source moment sketch]] explains how this statement changes the route to L529.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/source_moments/evidence/_index|exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py
```

The finite diagnostics prove no uniform source estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked sketch retains the unresolved complete-source estimate.
