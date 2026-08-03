---
name: spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence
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
updated: 2026-07-31T21:29:55Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/beam_deepening_formulation.txt|beam_deepening_formulation.txt]]: The pre-registered adversarial beam formulation (byte-exact adoption): 30-block alphabet, d<=16, beam stratified by H2 count, every H2/nonzero intersection forbidden.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/beam_dodge.py|beam_dodge.py]]: The beam search (adopted for provenance; its product is the witness below — not re-run by the driver).

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/beam_replay.json|beam_replay.json]]: Replay agreement: 0 H2/nonzero sites, 3 non-H2/nonzero sites, the recorded rho and H2 log2 Z range.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/beam_verdict.json|beam_verdict.json]]: The finite dodge witness: 27 H2 indices (9 in the last 10), zero nonzero shifts on H2, three non-H2 nonzero shifts, max depth 16, final rho=35.03 — and log2 Z on its H2 indices already 33.30 to 142.01, so it is NOT a Psi2 counterexample.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/dodge_budget.py|dodge_budget.py]]: The budget-inequality calibration g_j >= (3/2) log2 Phi_j - C*V at the witness's non-H2 shift sites, certified by exact rational cubing/power-of-two comparisons.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/dodge_verdict.json|dodge_verdict.json]]: Site constants 1.9866, 15.3273, 91.0024; least common integer C=92 at V=2 (C-1 rejected at each active maximum); finite-horizon only, outside the H2/t=0 hypothesis.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/intersection_table.txt|intersection_table.txt]]: Per-ensemble H2-intersection counts.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/main.py|main.py]]: Entry point: reproduces the display check, the beam-witness replay, and the dodge-budget constant in a temp copy; exits 0 only if all three reproduce.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/psi2_probe.py|psi2_probe.py]]: The exact display check at V=2 over the four e4 ensembles (all-block sweep, separator tree, deep separators, greedy bands): D3 and the full logarithmic chain by exact rational comparison at every H2_2/t!=0 index, plus the three display mutations.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/psi2_verdict.json|psi2_verdict.json]]: 37,963 words, 151,465 proper-prefix checks, 121,784 nonzero shifts all on the H2 skeleton, per-ensemble intersection fractions all 1.000000000, every mutation rejected on every inhabited prefix.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/replay_beam_witness.py|replay_beam_witness.py]]: Independent replay of the witness word from the saved block word.

[[spine_potential/L528_g2_prime_top_density_kill/routes/psi_shift_escape_display/evidence/site_table.txt|site_table.txt]]: Per-site exact data for the three non-H2 shift sites.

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
