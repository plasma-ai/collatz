---
name: theory/g1_tower/L831_greedy_inverse_trap/evidence
desc: |
  Replay of the terminating pd control and successful inverse word,
  complete six-state height closure, and all smaller forward seeds.
tags: []
sources: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# theory/g1_tower/L831_greedy_inverse_trap/evidence

[[theory/g1_tower/L831_greedy_inverse_trap/_index|..]]

[[theory/g1_tower/L831_greedy_inverse_trap/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L831_greedy_inverse_trap/evidence/main.py
```

The default and `--quick` runs agree. The checker uses exact integers,
the standard library and the shared evidence harness, writes no files,
and takes a few seconds or less.

The retained `assets/control.json` contains the complete 54-step word
from \(5871\) to 1, its initial whole-future pd inventory, the successful
inverse exponents, and the six-state height closure. The checker
recomputes every branch, carry, peak and suffix score.

The greedy-trap certificate separately checks all \(m=1,\ldots,5870\).
Each trajectory must reach an already verified terminating trajectory
without visiting \(20875\). No assumed convergence or arbitrary
lookahead licenses a result. The proof explains why this finite domain
excludes every smaller ancestor and why the finite height closure
excludes inverse words of every length.

These are author checks by Plasma AI, with no independent tier.
