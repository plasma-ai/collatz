---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/signed_schreier_geometry/evidence
desc: |
  Machine evidence for the signed Schreier geometry lead: the
  complete residue-class replay of Kohl's identities, the
  orbit/component correspondence checks, ball and descent profiles
  for G_T and G_5, the negative BFS control, the orbit-count
  corollary, and the descent-depth/stopping-time comparison.
tags: []
sources: []
created: 2026-07-26T09:23:52Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/signed_schreier_geometry/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/signed_schreier_geometry/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/signed_schreier_geometry/evidence/main.py|main.py]]: ...

***

main.py runs both legs (util/schreier_probe.py,
util/descent_probe.py); deterministic, standard library, about one
to three minutes; exit 0 = every exact check passes. The Schreier
leg writes output/results.json.
