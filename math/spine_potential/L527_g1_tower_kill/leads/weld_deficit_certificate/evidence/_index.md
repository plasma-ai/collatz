---
name: spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence
desc: |
  Exact-integer checks for the finite weld certificate: main.py replays
  the named witnesses, six complete finite certificates, the special
  demand shapes through V = 200, and three firing controls sub-minute;
  full_frontier.sh recomputes the exhaustive C-search frontier (~45 min).
tags: []
sources: []
created: 2026-07-31T07:10:39Z
updated: 2026-07-31T07:10:39Z
---

# spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/frontier_audit.py|frontier_audit.py]]: Fast audit of the exact-search frontier from preserved shard manifests — source hash, contiguous shard coverage, exact odd counts, zero-skip claims; does not replace the expensive sweeps.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/full_frontier.sh|full_frontier.sh]]: Recomputes the exhaustive finite frontier — compiles search_witness.c with strict warnings, runs the six contiguous odd-seed segments, audits the result (~45 min wall).

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/main.py|main.py]]: The sub-minute default check — exact integer arithmetic, no third-party imports; replays the named witnesses, six complete finite certificates, the special demand shapes through V = 200, and three firing controls.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/run_parallel_search.py|run_parallel_search.py]]: Compiles, shards, executes, and aggregates the exact C witness search.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/search_witness.c|search_witness.c]]: Exact bounded search for two post-tape compliant pd anchors — unsigned 128-bit arithmetic, anchor-to-anchor advance with pd flags and clearances from the exact L577 suffix-score definitions; mandatory per-shard output destination.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/verify_witness.py|verify_witness.py]]: Independent step-by-step verifier for C-search weld witnesses — stores the full shortcut-T orbit one step at a time and identifies maximal odd runs from adjacent parities.

***
