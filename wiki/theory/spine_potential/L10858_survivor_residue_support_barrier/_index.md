---
name: theory/spine_potential/L10858_survivor_residue_support_barrier
desc: "Sparse surviving parity classes force total variation near one at linear residue resolution, even after a linear number of deletions."
tags: []
sources: []
id: L10858
statement: |
  In B_H, let E_H be the sources whose first H shortcut steps have exactly
  H-2 odd inputs. For H>=4, |E_H|=binomial(H,2) and all E_H survive
  the first half-head test. For any nonempty subset F_H of E_H and any
  probability weights on F_H, the law of R(z) modulo 2^j has total
  variation distance at least 1-binomial(H,2)/2^j from uniform.
  Consequently deleting O(H) original atoms cannot make all surviving
  odd-count classes equidistributed at j=floor(cH), for any fixed c>0.
  Moreover the aggregate first-survivor image has O(2^(c0 H)) support
  for some c0<1, and hence its distance from uniform modulo 2^(H-1)
  tends to one, for any probability weights on its nonempty support.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:22:06Z
---

# theory/spine_potential/L10858_survivor_residue_support_barrier

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10858_survivor_residue_support_barrier/_proof|_proof]]: Sparse surviving parity classes force total variation near one at linear residue resolution, even after a linear number of deletions. Complete argument.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is claimed.

The support obstruction concerns full or fixed-class total variation. It does not refute a source-weighted exponential-moment estimate.

The [complete argument](_proof.md) gives the proof and its scope.

**Significance.** [[research/spine_potential/late_source_green/source_moments/_index|The original-source moment sketch]] explains how this statement changes the route to L529.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/source_moments/evidence/_index|exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py
```

The finite diagnostics prove no uniform source estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked sketch retains the unresolved complete-source estimate.
