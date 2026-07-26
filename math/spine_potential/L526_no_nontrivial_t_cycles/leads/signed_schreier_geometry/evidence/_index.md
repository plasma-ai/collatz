---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/evidence
desc: |
  Machine evidence for the signed Schreier geometry lead: the
  complete residue-class replay of Kohl's identities, the
  orbit/component correspondence checks, ball and descent profiles
  for G_T and G_5, the negative BFS control, the orbit-count
  corollary, and the descent-depth/stopping-time comparison.
tags: []
sources: []
created: 2026-07-26T09:23:52Z
updated: 2026-07-26T09:40:56Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/evidence/main.py|main.py]]: Driver
for the two probe legs: the Schreier leg replays Kohl's Proposition 2.1/2.2
identities on residue classes with the orbit/component correspondence, the
Schreier-ball and descent profiles for G_T and G_5, and the negative BFS
control; the descent leg checks the at-least-five-G_T-orbits corollary on Z
and the descent-depth bound d(n) <= 3 sigma_T(s(n)) + 1 against the measured
envelope and hard-seed census. Deterministic, one to three minutes; BFS legs
are evidence only within their stated radii.

***

main.py runs both legs (util/schreier_probe.py,
util/descent_probe.py); deterministic, standard library, about one
to three minutes; exit 0 = every exact check passes. The Schreier
leg writes output/results.json.
