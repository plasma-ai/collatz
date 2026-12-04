---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/coupled_suffix_selection
title: "Finite evidence for coupled suffix selection"
desc: "Recomputes the repaired joint-lift panels and the ordinary first-merger comparison."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Finite evidence for coupled suffix selection

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/coupled_suffix_selection/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/coupled_suffix_selection/main.py
```

The full default check takes about three minutes and uses exact integers.
It checks every first wait r<=3000 and all second waits, and every second
wait s<=200 and all first waits, at j_star and j_star+2^256. At
j_star+2^1160 the corresponding bounds are 1000 and 3. All unbounded
directions close by their proved lift thresholds; exhausted precision is
an error. The separate finite comparison processes all canonical
2<R<=10^6. These scopes supply no universal ordinary theorem.

All inputs are mathematical constants in the local helpers. Paths resolve
relative to the entry point; the code writes no files and reads no success
caches. Failed obligations remain errors under Python -O. Claim-local
entry points carry the separate theorem certificates.

`util/README.md` describes the files in `util/`.
