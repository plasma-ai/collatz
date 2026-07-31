---
name: g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence
desc: |
  The route's probe record and audits. Exact enumerations refute the
  uniform (F-2adic) depth-flatness input (DP-exact through g=200);
  the prefix-code/Hamming-tail obstruction memo survives an
  independent four-leg adversarial audit. The LTE-only
  reconstruction and the literal (-1)^v twist are refuted exactly.
  The fixed-weight lemma and weight-divergence factorisation isolate
  the exact repair fork. main.py reproduces all five recorded
  verdicts in a temp copy.
tags: []
sources: []
created: 2026-07-31T21:05:00Z
updated: 2026-07-31T21:29:55Z
---

# g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/_index|..]]

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/all_cells.tsv|all_cells.tsv]]: The exact fixed-weight cell enumeration (g=13..22) the audits cross-check against.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/audit_fixed_weight_lemma.py|audit_fixed_weight_lemma.py]]: DP audit of the lemma over every nonempty canonical cell through g=200 with cross-check against the enumerated cells.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/audit_obstruction.py|audit_obstruction.py]]: The memo's own small-case audit: clipped-code partition, cycle-rotation existence, support bound, Cauchy bound, off-by-one mutation, through g=10.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/audit_q1.py|audit_q1.py]]: Independent four-leg adversarial audit of the memo: exhaustive clipped-code converse and rotation-multiplicity checks, 80-digit entropy recomputation, DP cross-check, mutation battery.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/fixed_weight_lemma.txt|fixed_weight_lemma.txt]]: The candidate fixed-weight lemma memo (byte-exact adoption): at fixed (d,k) every feasible code has the same completion multiplicity, and the cycle-minimum rotation gives P_{d,k} = K_{d,k}^2/F_{d,k} <= (d-1-k) K_{d,k}^2/binom(d-2,k).

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/global_verdict.json|global_verdict.json]]: Weight-alone conditioning is insufficient: feasible-code major cells flat (slope 8.8e-6 bits/g) while ambient peaks rise 2.946 to 6.878 (slope 0.1251 bits/g) — the excess is entirely the support compression binom(n,k)/F_{d,k}.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/lemma_verdict.json|lemma_verdict.json]]: 811,543 cells, zero failures; identity, rotation bound, collision bound, cross-check all pass.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/lte_match_table.txt|lte_match_table.txt]]: Per-fibre bucket-collision and defect-share table.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/lte_probe.py|lte_probe.py]]: Exact k=2 near-collision census on the (13,21) and (14,23) fibres with two-defect classification and the corrected LTE split (exits 1 by design on falsification).

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/lte_verdict.json|lte_verdict.json]]: Two-defect pairs are 15/16851 and 139/420114 of b=12 collision pairs; the stated identity v2(3^u-1)=2+v2(u) fails at every odd u.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/main.py|main.py]]: Entry point: reproduces all five recorded verdicts (LTE, twist, obstruction audit, fixed-weight lemma, factorisation) in a temp copy; exits 0 only if every one reproduces.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/peak_table.txt|peak_table.txt]]: Enumerated peak ratios at g=18..23 (4.779 rising to 7.249) against the old g=13..15 band <= 3.46.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/prefix_collision_obstruction.txt|prefix_collision_obstruction.txt]]: The candidate-proof memo (byte-exact adoption): congruence mod 2^d is equality of the clipped composition code; the Hamming upper tail at d = floor(3g/2)+2 has limiting density 0.610025 > 1/2; Cauchy-Schwarz forces collision excess >= 2^{(0.0528...+o(1))g}.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/prefix_dp.py|prefix_dp.py]]: The exact prefix-code DP that reproduces every enumerated P_d and extends the collision ratios through g=200.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/prefix_dp_scale_table.txt|prefix_dp_scale_table.txt]]: Exact peak collision ratios g=25..200 (8.14 rising to 265,465.11).

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/prefix_dp_verdict.json|prefix_dp_verdict.json]]: DP agreement with all nine full-address enumerations plus the g=200 scale rows.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/q1_verdict.json|q1_verdict.json]]: The audit verdict at exhaustive g<=14: all four legs clean, refutation_found=false, zero DP mismatches through g=200.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/twist_gap_table.txt|twist_gap_table.txt]]: Per-width singular-value comparison table.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/twist_probe.py|twist_probe.py]]: The +/-1-twisted band-automaton comparison at W=2..24 with 128-step integer products (exits 1 by design on falsification).

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/twist_verdict.json|twist_verdict.json]]: The exact gauge coboundary T_j=(-1)^j D A_j D at every registered width; gap ratio exactly 1.

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/weight_divergence_factorisation.txt|weight_divergence_factorisation.txt]]: The exact remainder memo (byte-exact adoption): the all-code collision multiplier equals sum_k (mu_k^2/nu_k)(binom(d-2,k)/F_{d,k}), so its logarithm is the Renyi-2 divergence D_2(mu||nu) up to O(log d).

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/weight_factorization.py|weight_factorization.py]]: The factorisation checker against the DP rows (exact through g=200).

[[g2_divergence/L565_ks_mass_closing_composite/routes/carry_flatness_instrument/evidence/weight_factorization_verdict.json|weight_factorization_verdict.json]]: factorisation_ok=true on every row; the chosen-depth totals reproduce.

***

Exact integer/rational arithmetic in every verdict-bearing check; floats
appear only in reported logarithms and fits. Probe scripts are
CLI-parameterized and hard-guarded to their registered domains; a
falsified-as-probed probe exits 1 by design, so the driver asserts the
JSON verdict fields, never exit codes. Wider-run provenance: the g=18..23
full-address enumerations (up to 250,945,398 words at (23,37)) ran on the
compiled enumerator recorded in the probe pass; the DP reproduces their
every P_d exactly, so the adopted DP carries the record.

Re-run: `python3 main.py` (runs all five legs in a temp copy, ~30 s).
