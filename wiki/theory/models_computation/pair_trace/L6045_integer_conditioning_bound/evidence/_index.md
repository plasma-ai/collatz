---
name: theory/models_computation/pair_trace/L6045_integer_conditioning_bound/evidence
desc: "Complete source pools, invariant count classes, full affine cuts and an exact conditional survival certificate."
tags: []
sources: []
created: 2026-10-27T19:46:00Z
updated: 2026-10-27T19:52:58Z
---

# theory/models_computation/pair_trace/L6045_integer_conditioning_bound/evidence

[[theory/models_computation/pair_trace/L6045_integer_conditioning_bound/_index|..]]

[[theory/models_computation/pair_trace/L6045_integer_conditioning_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6045_integer_conditioning_bound/evidence/main.py
```

Default and quick modes have identical coverage. The exact computation
closes every positive source through 20000, checks whole conductors and
the conditioned affine cut, and bounds all omitted squared source mass
by $J_{58}^2/20001$. For original 27, the fourth excess class plus this
tail is strictly less than $1/9$. The written theorem therefore gives
relaxed survival greater than $8/9$ on $27+81\mathbb Z_3$ through time
58, with every incoming count included. The same pool verifies the
first gain at 59 and complete boundaries at prices at most 512.
Those profiles agree at times 41, 58 and 59, including the time at
which the new lower-count gain occurs.

The entry point normally uses less than ten seconds and 1 GiB. It reads
no cached outcome. General countable unions and stabilization follow
from the written proof, not the finite run. This is author evidence.
