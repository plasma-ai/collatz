---
name: theory/wall/wallb/d2_d3/L645_drift_threshold/evidence
desc: |
  Machine evidence for L645, three legs: main.py (the pre-event legs:
  T1-T3 on agreed rows, 243 events, gap-0 evaluation, crossing sups);
  event_law_driver.py (the repaired law: (GT) + drop ledger +
  repaired T4, the forward-from-event-state sweep, the pooled
  verification's counterexample and head-free collision, a drop-term
  mutation that must exit 1); event_pair_main.py (T7-T9, T5's exact
  scope, T8'(ii) on all 963 mismatch rows, the quarter-cut leg,
  L644(I)'s scope). Exact int/Fraction only; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d2_d3/L645_drift_threshold/evidence

[[theory/wall/wallb/d2_d3/L645_drift_threshold/_index|..]]

[[theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_law_driver.py|event_law_driver.py]]: ...

[[theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_pair_main.py|event_pair_main.py]]: ...

[[theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/main.py|main.py]]: ...

***

Run from the repo root:

```sh
python3 collatz/theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/main.py
python3 collatz/theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_law_driver.py --output /tmp/event_law_results.json
python3 collatz/theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_pair_main.py
```

Mutation tooth (must exit 1):

```sh
python3 collatz/theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_law_driver.py --mutate-omit-drop --output /tmp/event_law_mutation.json
```

main.py and event_pair_main.py write nothing; event_law_driver.py
writes only to the destination passed on its command line. Any
assertion failure exits nonzero.
