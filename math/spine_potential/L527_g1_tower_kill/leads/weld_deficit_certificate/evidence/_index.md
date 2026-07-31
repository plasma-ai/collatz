---
name: spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence
desc: |
  The finite weld certificate's evidence battery: the exact bounded C
  search for two post-tape compliant pd anchors with its sharded
  parallel driver and full-frontier recompute script, an independent
  step-by-step witness verifier, a fast shard-manifest audit, and the
  aggregating main leg (exact integers, no third-party imports).
tags: []
sources: []
created: 2026-07-31T08:44:21Z
updated: 2026-07-31T08:44:21Z
---

# spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/frontier_audit.py|frontier_audit.py]]: Fast audit of the exact-search frontier from preserved shard
manifests: source hash, contiguous shard coverage, exact odd counts,
zero-skip claims, hit-cap non-saturation; replays every hit.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/full_frontier.sh|full_frontier.sh]]: Recomputes the exhaustive finite frontier from scratch (about 45
minutes wall time).

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/main.py|main.py]]: The aggregating leg for the finite weld certificate and its executed
frontier; exact integer arithmetic, writes output/results.json,
rerunnable to a side destination without overwriting the preserved
artifact.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/run_parallel_search.py|run_parallel_search.py]]: Compiles, shards, executes, and aggregates the exact C witness
search.

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/search_witness.c|search_witness.c]]: Exact bounded search for two post-tape compliant pd anchors
(START END V OUTPUT_JSON [MAX_HITS]).

[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/evidence/verify_witness.py|verify_witness.py]]: Independent step-by-step verifier for the C-search weld witnesses:
full shortcut-T orbits, maximal odd runs from adjacent parities,
suffix-score definitions re-applied to every hit.

***
