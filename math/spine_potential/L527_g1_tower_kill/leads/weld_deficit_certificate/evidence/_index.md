---
name: spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence
desc: |
  The sub-minute exact checker, the record-post-tape/cost-law leg, and
  the exhaustive C sweep drivers behind the executed frontier.
tags: []
sources: []
created: 2026-07-31T07:59:34Z
updated: 2026-07-31T08:01:12Z
---

# spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/fpt/_index|fpt/]]: Exact checks for FACT A, the record-post-tape dichotomy and census,
FACT B, the pinned least witnesses, and the seed-cost law.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/frontier_audit.py|frontier_audit.py]]: audits sweep coverage, hashes, odd counts, and replays every hit stepwise in Python.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/full_frontier.sh|full_frontier.sh]]: compiles and runs the exhaustive odd-seed segments, then runs the audit.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/main.py|main.py]]: the sub-minute default checker for witnesses, certificates, demand shapes, and controls.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/run_parallel_search.py|run_parallel_search.py]]: shards the C sweep across cores with manifest output.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/search_witness.c|search_witness.c]]: the exact odd-seed sweep kernel.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/verify_witness.py|verify_witness.py]]: independent stepwise replay of a single seed.

***

main.py is the sub-minute default gate for the witnesses, certificates,
demand shapes, and controls. The remaining drivers reproduce the
exhaustive odd-seed sweep behind the executed frontier: search_witness.c
is the exact kernel, run_parallel_search.py shards it across cores with
a manifest, full_frontier.sh compiles, runs, and audits end-to-end,
frontier_audit.py checks coverage and replays every hit, and
verify_witness.py replays any single seed independently. The fpt/ leg
carries the record-post-tape dichotomy, census, and seed-cost-law
checks.
