---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/evidence
desc: |
  Complete smaller-seed absence tests for the original controls,
  exact prefix-recycling windows on full terminating futures,
  and an actual pd-record recycling success.
tags: []
sources: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/evidence/main.py
```

The default and `--quick` runs agree. Exact integers and rational
comparisons are used, with the standard library and shared evidence
harness. The checker writes no files and is expected to take a few seconds.
Its finite forward cache stays below 2 GiB.

The required witnesses are:

- Local `assets/controls.json`, with the complete terminating word of
  the prefix-recycling success and the seed-7 control.
- The retained terminating controls in the parent research topic's
  `evidence/assets/prefix_mergers.json`, read without alteration.
- L831's `evidence/assets/control.json`, for the greedy-trap control.

The complete forward census checks every \(1\le m<492783\) and
certifies termination of each trajectory it uses. It excludes every
smaller predecessor of the three endpoints \(29,103357,1971133\),
at their respective thresholds \(7,25839,492783\).
The available predecessor of \(23485\) is a positive control for
the same census. This is not an inverse-depth search.

For prefix recycling, every actual forward prefix through the first
visit to 1 and every padding exponent in its exact height window is
checked. Later prefixes end at 1 or 2 and have empty height windows,
as the proof establishes. The complete terminating words also determine
the whole-future pd decisions; no arbitrary lookahead is used.

L830 and L831 have their own evidence entry points. The universal
profile result rests on L830's written proof, and the greedy and exact
peak conclusions on L831's proof and evidence. No check decides H1
from a finite prefix or warrants an independent tier.
