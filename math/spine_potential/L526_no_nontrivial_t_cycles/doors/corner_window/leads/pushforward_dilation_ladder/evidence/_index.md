---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/pushforward_dilation_ladder/evidence
desc: |
  Machine evidence for the pushforward_dilation_ladder lead: main.py
  drives four stdlib-only exact-arithmetic engines (the corrected
  ladder + corner factor-mismatch certificate with the analogue
  battery and mandatory controls; the weight-agnostic wall with the
  m = 5 cousin-rig counter-models; the scarcity currency pre-kill;
  and the independent third implementation of the certificate with
  the formal free-ring identity proofs and the
  instrument-inside-the-class interpretation). Expected terminal
  line: status=pass. Run outputs land in output/ (git-ignored,
  regenerate-on-demand).
tags: []
sources: []
created: 2026-07-31T19:05:00Z
updated: 2026-07-31T19:07:27Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/pushforward_dilation_ladder/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/pushforward_dilation_ladder/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/pushforward_dilation_ladder/evidence/currency_probe.py|currency_probe.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/pushforward_dilation_ladder/evidence/dilation_wall.py|dilation_wall.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/pushforward_dilation_ladder/evidence/main.py|main.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/pushforward_dilation_ladder/evidence/resolve_checks.py|resolve_checks.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/pushforward_dilation_ladder/evidence/weight_wall.py|weight_wall.py]]: ...

***

Run from anywhere:

```sh
python3 evidence/main.py
```

Expected terminal line: `status=pass` (each engine also prints its own
per-check `[PASS]` rows and its own terminal `status=pass`).

- `main.py` — the driver; runs the four engines below, exits 0 only if all do.
- `dilation_wall.py` — R1–R3 and the bare-class wall: the corrected ladder
  (with the wrong-index mutation control), the exact corner factor-mismatch
  certificate (176 candidates, max overlap 67, 887,166 extra-congruence rows
  excluded), the 15-cell analogue battery, the inhabited twins, and the four
  mandatory verdict-flipping controls.
- `weight_wall.py` — R4: the weight-agnostic bit-splits and shuffle relation,
  the m = 5 cousin-rig counter-models and the computed empty-cell control,
  and the size-scope measurements.
- `currency_probe.py` — the scarcity pre-kill: (SC) is false at base-3 (4,2).
- `resolve_checks.py` — the third independent implementation of R2's
  certificate from independently derived closed forms; the free-ring formal
  zero proofs of (R2)/(R3)/(S) with NONZERO mutations; the R7
  instrument-inside-the-class interpretation at uniform cells of both rigs;
  the (7,3) and (21,9) cousin censuses (two nontrivial cycles, minima
  {13,17}; triple-traversal mechanism).
