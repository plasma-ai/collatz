---
name: g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep
desc: |
  The box-complete endpoint-window falsifier sweep: source m_0 <= 31
  odd, d_0 <= 400, all W <= 64 — 18,651 low-low windows, checks T1–T7
  green, carry-sign mutation 18,651/18,651, twin battery
  13,911/13,911, ghost vacuous, equal-face L328 routing + K-dagger
  witnesses, creature not excluded; driver, coordinate check, exact
  results, manifest, and SHA-256 pins.
tags: []
sources: []
created: 2026-07-30T13:37:07Z
updated: 2026-07-30T13:40:30Z
---

# g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep

[[g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling/evidence/_index|..]]

[[g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep/MANIFEST|MANIFEST]]: The sweep pack's manifest: what each artifact is, the declared box,
the check inventory, and the SHA-256 pins of the driver and results.

[[g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep/SHA256SUMS.txt|SHA256SUMS.txt]]: ...

[[g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep/coord_check.py|coord_check.py]]: independent raw-T coordinate check (O = D_0, nu = A_W on 500 windows).

[[g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep/sweep.py|sweep.py]]: the box-complete falsifier driver (exact integers; checks T1-T7 + both mutations + routing + creature).

[[g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep/sweep_results.json|sweep_results.json]]: the run of record's exact result fields (window counts, mutation tallies, margins).

***

The pack is self-verifying: sweep.py regenerates every field of
sweep_results.json from exact integers, coord_check.py independently
confirms the raw-T coordinate identification on a sample of windows,
and the MANIFEST with its SHA-256 pins states exactly which driver
and results constitute the run of record. A reader re-runs the driver
rather than trusting the committed results.
