---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/evidence
desc: "Shared exact implementations of the ordered-block claims and finite full-source comparisons."
tags: []
sources: []
created: 2026-10-27T18:11:24Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/evidence/main.py|main.py]]: ...

***

The claim entry points for L3364-L3367 run their respective exact
algorithms in util/. Those pages declare the finite input domains,
dependencies, arithmetic and limits. Required witnesses are regenerated
from the explicitly coded seeds and parity sequences, without private
artifacts or cached success records.

This research entry point runs the finite class comparison:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/evidence/main.py
```

It compares the nine named word sources at n in {12,24,48,80,120},
contacts floor(8n/5) and 2n, omitting actual and periodic cases above
n=48. There are exactly 70 cases, 48 rank two and 22 rank one.
It checks every pure-power prefix used, complete image inclusion,
source precision, full coefficient lift and original price. The
resulting one-norm numbers are costs of selected Euclidean-minimizing
lifts, not minima of the contact one-norm. Rank-one cases are recorded
without inventing a rank-two metric. Runtime is usually a few minutes.

Exact arithmetic uses Python integers, Fraction and python-flint.
The complete coefficient-kernel implementation is retained at
`wiki/theory/g1_tower/L3356_short_contact_primitive_witness/evidence/util/kernel.py`.
Its supporting imports resolve from the repository. Checker obligations
survive Python -O; logarithms and elapsed times are display data only.
All products are written to ignored output/. The checks confer only
author-recorded finite evidence, not an all-order size estimate.

`util/README.md` describes the files in `util/`.
