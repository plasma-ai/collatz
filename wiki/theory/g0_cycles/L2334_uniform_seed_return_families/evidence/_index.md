---
name: theory/g0_cycles/L2334_uniform_seed_return_families/evidence
desc: "Exact finite bases for 1052 fixed cores and the three periodic minus-reference families."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2334_uniform_seed_return_families/evidence

[[theory/g0_cycles/L2334_uniform_seed_return_families/_index|..]]

[[theory/g0_cycles/L2334_uniform_seed_return_families/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2334_uniform_seed_return_families/evidence/main.py
```

Both default and `--quick` execute the full domain. `util/tails.py` constructs
the 1052 cores from the claim's definition, computes their rational references
and proof-derived length/height bounds, and tests all 2700296 possible
failure cylinders. It reconstructs any admitted cylinder by its literal word
as an additional check. There are no admitted candidates in these failure
ranges; the maximum derived length is 301 and maximum enumerated height is 653.

`util/references.py` reconstructs the three positive minus cycles and all ten
phases, checks the exact base of the uniform long-prefix inequality, and
enumerates the 1435 short-prefix cylinders. It closes the actual seed sets
at heights 3 through 7 and replays high-return examples at heights 11 and 13.
The latter are valid high events outside their possible failure-height ranges.

Arithmetic is exact Python integers. The runtime is normally seconds, with
small memory use. Every mathematical guard raises on failure under `python -O`;
the main driver uses the shared Checker and propagates all exceptions. No
cached output is read or required. The infinite conclusions depend on the
proofs of L2333 and L2334, not on the number of finite checks. Standing is
author-recorded only.
