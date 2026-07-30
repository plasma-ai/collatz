---
name: wall/wallb/d2_d3/L645_drift_threshold/evidence
desc: |
  Machine evidence for L645: T1-T3 asserted at every epoch of every
  trace (all unit heads through 13 bits, both bump levels, window
  3*bitlen; 243 events fired), the three events of record recovered
  with m = -1, the gap-0 evaluation zeta_j = 1 - (2/3)^j and the
  crossing sups per gap. Exact int/Fraction arithmetic, standard
  library only; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-07-30T11:30:29Z
---

# wall/wallb/d2_d3/L645_drift_threshold/evidence

[[wall/wallb/d2_d3/L645_drift_threshold/_index|..]]

[[wall/wallb/d2_d3/L645_drift_threshold/evidence/main.py|main.py]]:
Self-contained all-assert leg for T1-T6; ~5 s; exit 0 = green.

***

Run from the repo root:

```sh
python3 math/wall/wallb/d2_d3/L645_drift_threshold/evidence/main.py
```

Single self-contained leg; writes nothing. Any assertion failure
exits nonzero.
