---
name: research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep
desc: |
  The box-complete endpoint-window falsifier sweep: source m_0 <= 31
  odd, d_0 <= 400, all W <= 64 — 18,651 low-low windows, checks T1–T7
  green, carry-sign mutation 18,651/18,651, twin battery
  13,911/13,911, ghost vacuous, equal-face L328 routing + K-dagger
  witnesses, creature not excluded; driver, coordinate check, exact
  results, and manifest.
tags: []
sources: []
created: 2026-07-30T13:37:07Z
updated: 2026-12-09T06:58:27Z
---

# research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep

[[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/evidence/_index|..]]

[[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep/MANIFEST|MANIFEST]]: The sweep pack's manifest: what each artifact is, the declared box,
and the check inventory.

[[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep/coord_check.py|coord_check.py]]: ...

[[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep/sweep.py|sweep.py]]: ...

***

The pack is self-verifying: sweep.py computes every field of its JSON
verdict from exact integers and prints it, coord_check.py independently
confirms the raw-T coordinate identification on a sample of windows,
and the MANIFEST states exactly what the driver checks. A reader re-runs
the driver; no run output is committed.

The Python scripts in this subdirectory are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
