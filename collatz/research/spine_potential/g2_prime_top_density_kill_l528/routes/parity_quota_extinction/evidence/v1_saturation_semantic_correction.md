---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/parity_quota_extinction/evidence/v1_saturation_semantic_correction
title: "Saturation-ledger v1 semantic correction"
desc: |
  Why the first side-leg run's 122 apparent failures of the saturation
  bound counted hops past the phi >= K exit and do not falsify the
  registered bound; the corrected code separates the two formulas.
tags: []
sources: []
created: 2026-07-31T02:39:05Z
updated: 2026-09-17T15:18:18Z
---

# Saturation-ledger v1 semantic correction

***

The first side-leg run reported 122 apparent failures of

```
hops <= (1.585 D-K)/3+4.
```

They do **not** falsify the registered saturation bound.  The v1 code counted
all depth-2 rail hops until the later fire/rail termination, whereas the
operator definition deletes only the class `phi>=K`: “exit” means the first
child with `phi<K`.  Subtracting K in the displayed bound makes this semantic
distinction explicit.

Example v1 witness: `K=16,D=19,phi=29` took nine hops to the rail end but
only five hops to leave `phi>=16`.  The registered bound is 8.705.

The v1 outputs are not retained; the corrected code supersedes them.  It
separately checks the full-ride formula and the saturation-exit formula,
applying the registered bound only to the latter.

