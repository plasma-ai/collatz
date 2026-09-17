---
name: theory/g2_divergence/b1/L189_regime1_window_discrepancy/evidence/verify
desc: |
  Second-route check for L189 from the fresh-context adversarial
  round: a fresh-region corridor sweep (an integer certificate at
  every prefix of every odd x0 in (99999, 200000) plus all odd
  x0 <= 60000 -- 3,225,557 certificates, a region no prior verification
  touched), a band-persistence attack over 30k seeds (worst
  run/p* = 0.0385), eight record climbers corridor-clean, and the
  p* thresholds re-derived by pure bisection. Exit 0 = all attacks
  survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L189_regime1_window_discrepancy/evidence/verify

[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/evidence/_index|..]]

[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the synmint-zeta band during L189's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim.

**What it closes.** The corridor sweep exercises a value region no
prior verification touched; the band-persistence leg is a new attack
shape (a run reaching p* would refute part (1) directly — real
orbits get nowhere near the certified kill); and the p* second route
re-derives all four certified thresholds by a structurally different
algorithm.

**Runtime.** ~2 s; no quick/full split (the `--quick` flag is
accepted and ignored).
