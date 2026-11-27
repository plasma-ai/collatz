---
name: theory/g0_cycles/L2452_unbounded_run_minimum_descent/evidence
desc: "Exact loop identities for unbounded run length, all exit-potential inequalities, minimum-state tests and comparison controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:43:58Z
---

# theory/g0_cycles/L2452_unbounded_run_minimum_descent/evidence

[[theory/g0_cycles/L2452_unbounded_run_minimum_descent/_index|..]]

[[theory/g0_cycles/L2452_unbounded_run_minimum_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2452_unbounded_run_minimum_descent/evidence/main.py
```

The shared research helper at
`wiki/research/g0_cycles/integral_return_folding/evidence/util/finite_folds.py`
checks the five elementary boundary/interior states, the full finite
potential certificate, and rational cycles including positive zero-saving
words. The fixed-loop identity proves the infinite j range; sampling
does not supply that conclusion. Default and quick modes agree and
take a few seconds. The mathematical argument remains author-recorded.
