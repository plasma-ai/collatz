---
name: theory/models_computation/L12014_source_bounded_incoming_runs
title: "A complete decoder with bounded incoming odd runs"
desc: "Original source size gives finite exact inverse search bounds for every specified number of odd runs; fixed-endpoint coverage can fail at every run count."
tags: []
sources: []
id: "L12014"
statement: "For N>2 define P_0=N-1 and P_r=3^bitlen(P_(r-1))-1. Every intermediate value in a halted shortcut path from a positive unit 1<a<N with at most r odd runs is <=P_r. Enumerating final runs by v=2^p(2^s y+1)/3^p-1, 1<=p<=v3(2^s y+1), 2^s y<=P_r, and recursing at unit v<=P_(r-1) gives a complete finite test for an earlier unit head at any unit y>=N with that run allowance. At the native pairs (N,y)=(7,13),(487,823), no smaller unit reaches y, even with unbounded incoming length."
status: proved
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T10:22:37Z
---

# A complete decoder with bounded incoming odd runs

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12014_source_bounded_incoming_runs/_proof|_proof]]: Original source size gives finite exact inverse search bounds for every specified number of odd runs; fixed-endpoint coverage can fail at every run count.

***

**Statement.** For N>2 define P_0=N-1 and P_r=3^bitlen(P_(r-1))-1. Every intermediate value in a halted shortcut path from a positive unit 1<a<N with at most r odd runs is <=P_r. Enumerating final runs by v=2^p(2^s y+1)/3^p-1, 1<=p<=v3(2^s y+1), 2^s y<=P_r, and recursing at unit v<=P_(r-1) gives a complete finite test for an earlier unit head at any unit y>=N with that run allowance. At the native pairs (N,y)=(7,13),(487,823), no smaller unit reaches y, even with unbounded incoming length.

**Standing.** Author-recorded, tier 0. The [full argument](_proof.md) has no independent examination or Lean verification. No full Collatz proof or global reserve payment is asserted.

**Dependency roles.** The proof uses elementary exact arithmetic and the displayed native paths.

**How to verify.** Read the proof and run the shared [exact evidence](../../../research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py):

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py
```

The finite replay does not prove the infinite statements without the argument. All checks remain active under python -O; no Lean or external theorem is used.

## Roadmap

The stated result is closed at author standing. The [[research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/_index|growing merger sketch retains the all-input coverage and switching gap]]; the three block exclusions and optional floors remain separate.
