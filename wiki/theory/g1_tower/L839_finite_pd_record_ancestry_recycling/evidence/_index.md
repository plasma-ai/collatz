---
name: theory/g1_tower/L839_finite_pd_record_ancestry_recycling/evidence
desc: |
  Retained exact seeds, complete compressed carry grids, and replay
  of two pd-floor advances with no fresh live origin, a semantic
  deletion control, a terminal completion, and two consecutive
  post-tape advances through the same earlier ancestry set.
tags: []
sources: []
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# theory/g1_tower/L839_finite_pd_record_ancestry_recycling/evidence

[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/_index|..]]

[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L839_finite_pd_record_ancestry_recycling/evidence/main.py
```

The driver uses exact integers, the standard library, `tools`,
and the adjacent L838 grid helper. Default and `--quick` have
the same scope; runtime is under one minute. No files are written.

`assets/controls.json` contains both staircase seeds in hexadecimal,
their defining parameters, the complete marked original-label sets,
the cumulative counts, and the deletion and transplantation inputs.
The seed definitions are checked by the L829 congruence, not by
a checksum. The two staircase witnesses were selected by an
author search over exact natural completions; replay checks
the retained witnesses rather than repeating discovery.

Four compressed JSON assets retain every row of the full grids:

| Asset | Complete resets retained | Role |
| --- | --- | --- |
| `staircase_3_7.json.gz` | `6` | Depths `15,20,...,45`, marked depths `24,27` |
| `staircase_10_10.json.gz` | `9` | Depths `50,55,...,95`, marked depths `54,57` |
| `terminal_825.json.gz` | `2` | L825's exact completion to the unit cycle |
| `post_tape_prelude.json.gz` | `544` | All 539 prelude resets and five subsequent profile resets |

Each asset contains its initial integer and all initial origin
positions, then every row's input, addend, incoming-carry bit
field, output, and flushed width, along with every reset's
carrier-origin allocation and final label masks. Every column
is represented; the width is derived from the full actual
input, never imposed as a cutoff. The directed ancestry graph
is fixed by these fields and the L838 cell convention.

The checker compares every retained row with fresh construction,
checks each cell equation independently of its recorded success,
replays the actual parity guards, and propagates the origins.
Set equality, not just matching cardinality, certifies the
absence of a fresh initial label at the marked reset.

The pd inventory through the word end uses
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829's proved bound on every subsequent score]].
The checker verifies its required endpoint inequality and
all actual padded branches. The terminal control instead
reaches one by its exact retained formula and has the
known `(10)` tail. Neither uses an arbitrary lookahead.

Two additional controls support the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_ancestry/_index|replacement-method post-mortems]].
Deleting original core bit 94 changes parity at time 109,
although that label is absent from all five early forced-block
sets. The transplantation control has an exact 1608-bit seed
and enters the first profile's time-16 suffix at time 1608.
The same marked pd pair therefore occurs at times 1697 and
1735, where all initial seed digits are zero. Its 539
backward exponents and entire prelude grid are retained.
Before each inverse step, the checker enumerates every exponent in
`[2,7]` whose predecessor is integral and prime to three, and verifies
that the retained exponent is the least one. All 539 choices are checked
in backward construction order, starting at the actual target suffix.
Future pd assertions transfer because the endpoint is the
same actual positive integer, not because of finite
similarity of two trajectories.

The same transplanted seed also has successive marked pd
times 1613,1636,1664, at depths 15,18,21. The two crossed
resets, numbered 539 and 540, both use exactly the same
687-member initial-origin set that had already been
collected before entry. Every such origin is at an
initial position at most 1369. The asset stores the
full set and the subsequent cumulative counts; the
checker verifies the repeated set equality and both
full-orbit depth floors. A subsequent reset does
introduce fresh origins, and time 1808 is pd of depth
zero. These boundaries are part of the retained control.

These are author checks. No H1 property is certified for
the completions, and the full-H1 consumption implication
remains open.
