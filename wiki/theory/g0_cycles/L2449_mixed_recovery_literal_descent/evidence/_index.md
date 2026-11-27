---
name: theory/g0_cycles/L2449_mixed_recovery_literal_descent/evidence
desc: "Exact macro identities, complete ordinary window replay and four sign or multiplier comparison cycles."
tags: []
sources: []
created: 2026-10-27T18:19:39Z
updated: 2026-10-27T18:19:39Z
---

# theory/g0_cycles/L2449_mixed_recovery_literal_descent/evidence

[[theory/g0_cycles/L2449_mixed_recovery_literal_descent/_index|..]]

[[theory/g0_cycles/L2449_mixed_recovery_literal_descent/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2449_mixed_recovery_literal_descent/evidence/main.py
```

Default and `--quick` check the same explicit P,Q,B2,B3 identities,
separate totals and exit savings; all odd vertices on ordinary open
source and target paths for both recovery windows; and the four positive
3x-1 or 5x+1 comparison cycles. All inputs are exact words in the
program; no cached output is read. The checks use integer and rational
arithmetic and fail under optimized Python too. Allow a few seconds.

The infinite cyclic composition, full-conductor ordinary transfer and
primitive comparison are proved in the owning proof. This finite replay
does not establish unrestricted source coverage or an independent tier.
