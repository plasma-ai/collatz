---
name: spine_potential/L528_g2_prime_top_density_kill/leads/rozier_terracol_import/evidence
desc: |
  Exact re-derivation of the bracket at tail minima, independent
  enumeration reproducing all 593 paradoxical window pairs and the
  source's seven (j, q) counts, full v2(x+1) endpoint distributions,
  and the bracket-constant control (1/(3h) ↦ 1/(4h) fails on all 593).
tags: []
sources: []
created: 2026-07-29T22:15:27Z
updated: 2026-07-29T22:23:12Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/rozier_terracol_import/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/rozier_terracol_import/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/rozier_terracol_import/evidence/DERIVATION|DERIVATION]]: The boxed exact finite tail-minimum bound and the two-part obstruction to the asymptotic instantiation.

[[spine_potential/L528_g2_prime_top_density_kill/leads/rozier_terracol_import/evidence/FORMULATION|FORMULATION]]: The P1 formulation frozen before execution.

[[spine_potential/L528_g2_prime_top_density_kill/leads/rozier_terracol_import/evidence/output.json|output.json]]: Counts (593 pairs, 550 starts, the seven (j, q) source counts),
distribution tables, and control outcomes.

[[spine_potential/L528_g2_prime_top_density_kill/leads/rozier_terracol_import/evidence/probe.py|probe.py]]: Fraction-exact enumeration of all paradoxical windows with starts
3 ≤ n ≤ 4614 (every start reaches 1 within 150 steps, so the
enumeration is complete), bracket check on all 593 pairs, endpoint
v2(x+1) distributions, and the bracket-constant mutation control.

***

What this folder establishes: the imported bracket holds exactly at every
tail minimum in the complete enumerated range — all 593 paradoxical window
pairs from 550 starts reproduce the source's seven (j, q) counts, the
endpoint v2(x+1) distributions are recorded in full, and the bracket
constant is load-bearing (the 1/(3h) ↦ 1/(4h) weakening fails on all 593
pairs, so the check is not vacuous). The derivation note carries the boxed
exact finite tail-minimum bound together with the two-part obstruction to
instantiating it asymptotically; the formulation note freezes the checked
statement as it stood before execution. Rerunning probe.py regenerates
output.json; committed outputs carry no evidentiary weight on their own.
