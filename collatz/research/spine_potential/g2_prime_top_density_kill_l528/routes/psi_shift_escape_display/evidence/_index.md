---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence
desc: |
  The display machine-check and the dodge-budget calibration. The
  exact D3/logarithmic chain holds at all 151,465 inhabited prefixes
  over four e4 ensembles with every nonzero shift on the H2 skeleton
  and all three mutations rejected; a beam adversary at d<=16 shows
  the 100% finite intersection is a bounded-alphabet artifact; the
  budget inequality at the witness's non-H2 sites needs least integer
  constant 92 at V=2. main.py reproduces all three verdicts.
tags: []
sources: []
created: 2026-07-31T21:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/beam_deepening_formulation.txt|beam_deepening_formulation.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/beam_dodge.py|beam_dodge.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/beam_replay.json|beam_replay.json]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/beam_verdict.json|beam_verdict.json]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/dodge_budget.py|dodge_budget.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/dodge_verdict.json|dodge_verdict.json]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/intersection_table.txt|intersection_table.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/psi2_probe.py|psi2_probe.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/psi2_verdict.json|psi2_verdict.json]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/replay_beam_witness.py|replay_beam_witness.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/psi_shift_escape_display/evidence/site_table.txt|site_table.txt]]: ...

***

Exact integer/rational arithmetic in every verdict-bearing check. The
beam control's meaning is scoped: it falsifies only the naive
extrapolation that the observed 100% finite H2 intersection is
unavoidable — the display itself survives every check, and the witness's
own H2 indices carry log2 Z far above any bounded cap. The dodge-budget
constant is calibration at a bounded word: any finite word admits some
constant, and these sites are not where the H2 gap inequality applies;
nothing uniform about the infinite dodge profile is claimed either way.

Re-run: `python3 main.py` (runs all three legs in a temp copy, ~10 s).
