---
name: theory/g1_tower/L832_inverse_spine_localization/evidence
desc: |
  Exact inverse searches compared with forward iteration, signed-shadow
  identities, both ternary anchor barriers, actual smaller joins and
  natural finite pd controls with whole-future certificates.
tags: []
sources: []
created: 2026-10-21T17:22:00Z
updated: 2026-10-21T17:30:27Z
---

# theory/g1_tower/L832_inverse_spine_localization/evidence

[[theory/g1_tower/L832_inverse_spine_localization/_index|..]]

[[theory/g1_tower/L832_inverse_spine_localization/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L832_inverse_spine_localization/evidence/main.py
```

Default and `--quick` runs agree. The checker uses exact integer arithmetic,
the standard library and the shared evidence harness. It reads
`assets/controls.json`, writes nothing, and is expected to finish within
thirty seconds and one GiB of memory. Every check remains active under
Python optimization.

For `D=1,...,6`, even `u=2,...,32`, `y=2^D u-1`, and target bounds
`N=y` and `N=max(3,2 floor(y/4)+1)`, it compares complete inverse
enumeration with independent forward iteration at `r=r0,...,r0+7`.
It verifies the exact predecessor-set equality, all signed identities
and necessary height inequalities, including actual departures from the
known spine. The inverse enumeration uses a proved geometric bound on
the remaining path. It does not impose a maximum on intermediate values.

The two ternary-anchor exclusions are tested on every eligible odd
`y<=511` and every positive allowed spine depth. Exact localization
windows are checked for excess zero through forty. Two named joins
from the actual pd source `111` retain their full inverse words and
its complete future through the cycle `{1,2}`.

Eight natural controls retain the seeds and words from L830's
construction, at initial depths `3,6,12,24`, with respectively
`1,2,3,5` increasing runs. Each pair prescribes residues zero and one
modulo `3^A`, for `A=2,4,6,10`. Every branch and the global endpoint
score certificate is replayed. These are finite-profile controls;
the checker makes no H1 or convergence assertion about them.

The universal statements rest on the written proof. This is author
evidence by Plasma AI, not independent verification.
