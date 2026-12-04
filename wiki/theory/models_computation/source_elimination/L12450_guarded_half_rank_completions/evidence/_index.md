---
name: theory/models_computation/source_elimination/L12450_guarded_half_rank_completions/evidence
title: "Exact evidence for L12450"
desc: "Replays thirty full-divisor entrances and all native suffixes through 4096, checks the two retained full-word identities and all four control cycles."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for L12450

[[theory/models_computation/source_elimination/L12450_guarded_half_rank_completions/_index|..]]

[[theory/models_computation/source_elimination/L12450_guarded_half_rank_completions/evidence/main.py|main.py]]: ...

***

Replays thirty full-divisor entrances and all native suffixes through 4096, checks the two retained full-word identities and all four control cycles.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12450_guarded_half_rank_completions/evidence/main.py
```

Arithmetic is exact integer or rational arithmetic. Required inputs resolve
relative to these files. Default execution runs the complete stated check;
expected runtime under ten seconds. Failed obligations raise even under Python -O.
The code writes no files. The infinite reductions are in the proof page,
not inferred from finite success. No independent review is claimed.

`assets/README.md` describes the files in `assets/`.
