---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence
desc: |
  Exact probes for the carry-spectrum order-gap route. probe.py:
  exhaustive spectrum census at A <= 11 (L371(ii) bottom controls,
  24-rung ladder prefixes, one-sided gaps at literal targets on both
  completions). deep_probe.py: K <= 20 seven-rung rigidity and the
  valuation-decoder target scans at upper-convergent cells. Both exit
  0 from this location; outputs run.log and deep_run.log end PROBE_OK.
tags: []
sources: []
created: 2026-07-31T16:20:00Z
updated: 2026-07-31T16:11:26Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/deep_probe.py|deep_probe.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/deep_run.log|deep_run.log]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/formulation|formulation]]: The probed formulation, verbatim: exhaustive spectrum census with
L371(ii) controls, 24-rung ladder prefixes, one-sided gaps at literal
targets, K <= 20 rigidity deepening, and the bounded valuation-decoder
target scans at upper-convergent cells.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/probe.py|probe.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/run.log|run.log]]: ...

***

Run from this directory:

```sh
python3 probe.py --max-A 11 --ladder-rungs 24 --target-cap 12
python3 deep_probe.py --max-K-ladder 20 --ladder-rungs 12 --max-x 2048
```

Both are exact integer computations (standard library only) with
internal finite bounds; each asserts its controls and ends `PROBE_OK`
on success. `run.log` and `deep_run.log` are the captured outputs of
exactly these invocations.
