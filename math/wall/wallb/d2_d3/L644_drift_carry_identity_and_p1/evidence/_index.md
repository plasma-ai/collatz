---
name: wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence
desc: |
  Machine evidence for L644, six legs: the (I)/P1/C1 identity walk
  (every first mismatch, heads < 2^14), the independent l=1
  re-derivation with both-sign census (heads < 2^18), the offset
  log-ratio identity and locus probe, valuation-1 rigidity both
  directions, the twin offset-3 family, and the corridor hunt near
  the family (report-only). Standard library only; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-07-30T11:48:33Z
---

# wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence

[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|..]]

[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/corridor_hunt.py|corridor_hunt.py]]:
3-adic family-neighbourhood hunt for a corridor falsifier;
report-only, exit 0 always — evidence, never a floor.

[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/independent_l1.py|independent_l1.py]]:
Independent re-derivation from the stated rule: closed identity,
bit-length ledger, window law, carry cap, margin-class census,
both signs; all-assert.

[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/main.py|main.py]]:
Aggregating entry point: runs the six legs in order, fails if any
fails; ~2 min.

[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/offset_is_logratio.py|offset_is_logratio.py]]:
Addendum (L)'s identity at every event plus the algebraic locus
probe (reports; asserts the identity, never absence).

[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/out/_index|out/]]: Machine-written run output (p1_lemma.json, independent_l1.json,
offset_is_logratio.json, twin_family.json, corridor_hunt.json),
regenerated on every run of evidence/main.py. Committed for
inspection only; carries zero evidentiary weight -- verify by
re-running.

[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/p1_lemma.py|p1_lemma.py]]:
The identity (I) term by term, eta >= zeta/2 on e >= 1 traces, P1
and C1 at every positive-margin event; all-assert.

[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/twin_family.py|twin_family.py]]:
The twin d = 3 family fires as stated at every member; the plus
low-offset census; all-assert on the family law.

[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/val1_rigidity.py|val1_rigidity.py]]:
Addendum (V) asserted in both directions with sharpness.

***

Run from the repo root:

```sh
python3 math/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/main.py
```

Six legs, run in order by `main.py`; any assertion failure exits
nonzero; runtime ~2 min. The exhaustive 2^30/2^28 domain facts
re-run from the fenced C source on the claim's `scan_ext_c` page
(not part of this battery; ~minutes at -O3).
