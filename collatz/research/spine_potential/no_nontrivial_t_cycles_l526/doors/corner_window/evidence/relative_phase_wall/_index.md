---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall
desc: |
  The relative_phase_wall page's engines (stdlib, exact; Delta is
  never materialized): phase_wall.py — the rational-log certificate
  for Delta > 2^(A-74), the weighted-binomial C(A,K) certificate, the
  92-block data, and finite phase models, run with its controls by
  run_all.py; phase_wall_extension.py — its four extensions;
  three mutually independent re-derivations using disjoint log
  decompositions; the (7,5) exemplar replay; and main.py
  orchestrating the full battery.
tags: []
sources: []
created: 2026-07-31T11:26:27Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall/converge_independent.py|converge_independent.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall/independent_wall_check.py|independent_wall_check.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall/main.py|main.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall/phase_wall.py|phase_wall.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall/phase_wall_extension.py|phase_wall_extension.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall/rerun_exemplar_75.py|rerun_exemplar_75.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall/resolve_independent.py|resolve_independent.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall/run_all.py|run_all.py]]: ...

***

The wall's battery is deliberately redundant: the attack pair, the
phase_wall_extension.py extensions, and two later fully independent
implementations use disjoint logarithm decompositions and separate
counting routes, so no shared series or code path can carry a common
bug. main.py runs everything, including the verdict-flipping controls,
into a temporary output tree.
