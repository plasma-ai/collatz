---
name: theory/spine_potential/L8981_source_band_absolute_walsh
desc: "A uniform absolute Walsh bound on each original source band fails at its highest image band."
tags: []
sources: []
id: L8981
statement: |
  There is S<infinity such that, for every K>=1 and every H>=1 with
  a=(G(v 1_(B_K)))1_(B_H) nonzero,
  sum_(xi subset [0,H))|kappa|^|xi||a_hat(xi)|<=S||a||_1,
  using the constants and characters of L8972.
status: refuted
tier: 0
depends_on: [L8971, L8972]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:30:36Z
---

# theory/spine_potential/L8981_source_band_absolute_walsh

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8981_source_band_absolute_walsh/_refutation|_refutation]]: A uniform absolute Walsh bound on each original source band fails at its highest image band. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L8971_integer_source_target_horizon/_index|L8971 isolates the highest target band]]; [[theory/spine_potential/L8972_size_window_walsh_identity/_index|L8972 supplies the Walsh constants and identity]].

The [complete argument](_refutation.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated counterexample is established at author scope. The linked research sketch retains the unresolved full-source estimate.
