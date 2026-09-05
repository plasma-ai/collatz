---
name: theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence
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
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|..]]

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/corridor_hunt.py|corridor_hunt.py]]: ...

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/independent_l1.py|independent_l1.py]]: ...

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/main.py|main.py]]: ...

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/offset_is_logratio.py|offset_is_logratio.py]]: ...

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/p1_lemma.py|p1_lemma.py]]: ...

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/twin_family.py|twin_family.py]]: ...

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/val1_rigidity.py|val1_rigidity.py]]: ...

***

Run from the repo root:

```sh
python3 collatz/theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/main.py
```

Six legs, run in order by `main.py`; any assertion failure exits
nonzero; runtime ~2 min. The exhaustive 2^30/2^28 domain facts
re-run from the fenced C source on the claim's `scan_ext_c` page
(not part of this battery; ~minutes at -O3).

Finite corridor minima and twin-family values are retained at
`assets/corridor_hunt.json` and `assets/twin_family.json` for inspection and
reuse. The scripts continue to write regenerated results under ignored
`output/`; retained data does not replace rerunning the checks.
