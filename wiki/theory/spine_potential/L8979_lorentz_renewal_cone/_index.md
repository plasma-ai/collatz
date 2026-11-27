---
name: theory/spine_potential/L8979_lorentz_renewal_cone
desc: "Lorentz concentration and the source-sized band envelope do not form an invariant forced-renewal class."
tags: []
sources: []
id: L8979
statement: |
  For every finite E,C there exists finite Cprime such that each nonnegative
  a>=v satisfying a(B_H)<=E*2^(-H/4) and L_H(a 1_(B_H))<=C*a(B_H)
  for all H>=0 has L_H((v+Ga)1_(B_H))<=Cprime*(v+Ga)(B_H) for every H>=1.
  Here G,v and L_H are the positive size-window and Lorentz objects.
status: refuted
tier: 0
depends_on: [L8974, L8963, L8978]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:30:36Z
---

# theory/spine_potential/L8979_lorentz_renewal_cone

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8979_lorentz_renewal_cone/_refutation|_refutation]]: Lorentz concentration and the source-sized band envelope do not form an invariant forced-renewal class. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L8974_fractional_window_norm/_index|L8974 supplies the initial divisor-norm estimate]]; [[theory/spine_potential/L8963_transported_seed_moment/_index|L8963 bounds the unperturbed transported band mass]]; [[theory/spine_potential/L8978_critical_weak_moment/_index|L8978 defines the Lorentz functional]].

The [complete argument](_refutation.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated counterexample is established at author scope. The linked research sketch retains the unresolved full-source estimate.
