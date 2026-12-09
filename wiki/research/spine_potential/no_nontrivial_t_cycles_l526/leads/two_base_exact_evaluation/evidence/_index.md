---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence
desc: |
  The exact evaluation-law probe: channelized q-Lucas congruence law
  survives; the scalar instantiation fails 47/100 block tests with
  both exact controls passing — the 3^l suffix-count channel is
  load-bearing — and the visible-affine instantiation dies on finding
  no nonidentity affine stabilizer. Exit 0 = green.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence/formulation|formulation]]: The exact formulation probed: the channelized q-Lucas law versus the
scalar and visible-affine instantiations, with both controls named.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence/probe.py|probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence/verdict|verdict]]: Probe verdict: the channelized law survived; scalar and
visible-affine died 47/100 block tests with both exact controls
passing.

***

One probe flanked by its formulation and verdict notes: the
channelized q-Lucas law against the scalar and visible-affine
instantiations, with both exact controls named up front. The committed
log is provenance only — re-run `probe.py` (enrolled as `# evidence: entry`)
from the repository root with
`uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence/probe.py`;
exit 0 is green.
