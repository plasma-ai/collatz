---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection
desc: "Exact source, difference-form, equal-slope and positive-cone evidence."
tags: []
sources: []
created: 2026-10-27T17:43:34Z
updated: 2026-12-04T04:00:12Z
---

# research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection/main.py|main.py]]: ...

***

The entry point `main.py` reconstructs every retained witness in `assets/witnesses.json` using exact arithmetic and the declared full finite domain. Local implementation is in `util/`; `output/` is disposable. Both CLI modes run the full checks. No finite test proves the open quantitative cone bound or positive exit occupation.

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection/main.py
```

`assets/README.md` and `util/README.md` describe the files in those
folders.
