---
name: research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/evidence
desc: |
  Exact finite diagnostics for the irregular H1 word, affine height and
  reset identities, rational-base halving, and transported controls.
tags: []
sources: []
created: 2026-10-26T05:03:39Z
updated: 2026-10-26T05:03:39Z
---

# research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/evidence

[[research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with the repository environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/evidence/main.py
```

The full check normally takes a few seconds, uses exact integer and
rational arithmetic, and also runs under `python -O`. It constructs all
inputs deterministically and writes disposable JSON only to `output/`
or the directory selected by `--outdir`.

The
[[research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/_index|owning
source-interface audit]] states the checked domains and proves the
infinite word deductions separately. Finite realizers do not establish
one infinite integer orbit, and these author checks award no independent
verification tier.
