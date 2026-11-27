---
name: theory/g0_cycles/L8621_binary_sigma_exclusion/evidence
desc: "Exact author checks for L8621, with its finite scope separated from the uniform question."
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:23:11Z
---

# theory/g0_cycles/L8621_binary_sigma_exclusion/evidence

[[theory/g0_cycles/L8621_binary_sigma_exclusion/_index|..]]

[[theory/g0_cycles/L8621_binary_sigma_exclusion/evidence/main.py|main.py]]: ...

***

The entry point calls the retained helpers under
`wiki/research/g0_cycles/nonone_returns/evidence/util/`.
All computations use integers and exact fractions, with failures retained
under optimized Python. It reads no search cache or private artifact.

For L8619 the proof is analytic and these are calibration checks. For
L8620 and L8621 the complete explicit word witnesses are replayed. For
L8622 the full declared finite domains are recomputed; success leaves
the uniform order statement open. Runtime is normally under a few minutes
in the repository environment.

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8621_binary_sigma_exclusion/evidence/main.py
```
