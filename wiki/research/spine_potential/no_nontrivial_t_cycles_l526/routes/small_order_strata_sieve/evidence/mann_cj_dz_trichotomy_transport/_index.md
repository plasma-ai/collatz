---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/mann_cj_dz_trichotomy_transport
desc: |
  The trichotomy-skeleton probe: exhausts all 106,854 residual
  supports at d in {6,18,28}, checks every exact rational relation
  space equals the span of contained signed prime polygons, and
  certifies the rank over Q (Hadamard 216 < 1000003). Exit 0 = green.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/mann_cj_dz_trichotomy_transport

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/mann_cj_dz_trichotomy_transport/formulation|formulation]]: The transported Mann/CJ/DZ trichotomy formulation and the exhaustive
support-checking protocol at d in {6,18,28}.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/mann_cj_dz_trichotomy_transport/probe.py|probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/mann_cj_dz_trichotomy_transport/verdict|verdict]]: Probe verdict: zero exceptions across 106,854 supports; every
relation space equals its polygon span; rank certified over Q.

***

One probe run against a formulation fixed before probing, its verdict
recorded beside it: the transported trichotomy skeleton holds
exception-free on the exhausted supports. The committed log is
provenance only — re-run `probe.py` (enrolled as `# evidence: entry`)
from the repository root with
`uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/mann_cj_dz_trichotomy_transport/probe.py`;
exit 0 is green.
