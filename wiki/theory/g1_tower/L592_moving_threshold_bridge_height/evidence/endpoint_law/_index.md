---
name: theory/g1_tower/L592_moving_threshold_bridge_height/evidence/endpoint_law
desc: |
  Exact-integer evidence for the W-uniform endpoint bridge law and the
  budget legs of its moving-threshold composition, with the
  countermodel harness whose honest surviving role the claim's §3
  states.
tags: []
sources: []
created: 2026-07-29T20:00:00Z
updated: 2026-09-09T05:20:38Z
---

# theory/g1_tower/L592_moving_threshold_bridge_height/evidence/endpoint_law

[[theory/g1_tower/L592_moving_threshold_bridge_height/evidence/_index|..]]

[[theory/g1_tower/L592_moving_threshold_bridge_height/evidence/endpoint_law/main.py|main.py]]: ...

***

`main.py` uses Python's exact integers only in every mathematical
decision.  It enumerates the required saturation skeletons
\(2^N-1,2^N-3,2^N-5\) for \(2\le N\le200\), mutation controls, real
finite orbit windows, abstract budget countermodels, both record-margin
schedules, the \(g\equiv1\) exact-realizer schedule, and two H2 schedules.

From this directory:

```sh
python3 main.py
```

The driver re-runs the import row's (L591) `evidence/main.py` as a
subprocess and gates on its exit code, so the row's own checks execute
live on every run; nothing is read from a cached summary.
`--import-driver` overrides the default in-repo path to that driver; its
fresh results land in `output/import_row_results.json` beside this
driver's own output.

`--output` changes the output destination; by default the driver writes
disposable `output/results.json` beside itself (zero evidentiary weight;
regenerated on every run).
