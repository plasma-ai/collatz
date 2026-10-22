---
name: theory/g1_tower/L830_ternary_prescribed_pd_completion/evidence
desc: |
  Exact residue-preserving profile completions, every actual branch,
  the infinite-tail endpoint bound, and a second certified pd cutoff.
tags: []
sources: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# theory/g1_tower/L830_ternary_prescribed_pd_completion/evidence

[[theory/g1_tower/L830_ternary_prescribed_pd_completion/_index|..]]

[[theory/g1_tower/L830_ternary_prescribed_pd_completion/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L830_ternary_prescribed_pd_completion/evidence/main.py
```

The default and `--quick` runs agree. The checker uses exact integers,
the standard library and the shared evidence harness, writes no files,
and is expected to take a few seconds.

It covers all words of lengths 3 through 7 that start with one and
contain at least three ones, every \(A=0,1,2,3\), and every residue
modulo \(3^A\). It checks both congruences, every branch, the endpoint
and binary-length bounds, and the exact initial pd inventory against a
second actual-orbit calculation with a proved global cutoff.

The infinite conclusion comes from the endpoint estimate and the written
proof, not from testing a long arbitrary continuation. These are author
checks by Plasma AI; no H1 or convergence test is asserted.
