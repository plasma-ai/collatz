---
name: theory/g0_cycles/L11491_terminal_anchor_uniqueness
title: "All-scale uniqueness of a terminal input anchor"
desc: "For P={1,5,7,10,17,25,37,55,82,41,61,91,136,68,34} and S={1,5,7,11,13,19,23,31,35,43,83,137}, every integer x>181439 has at most one a in P for which core6(x+a) belongs to S, where core6 removes all factors 2 and 3."
tags: []
sources: []
id: L11491
statement: "For P={1,5,7,10,17,25,37,55,82,41,61,91,136,68,34} and S={1,5,7,11,13,19,23,31,35,43,83,137}, every integer x>181439 has at most one a in P for which core6(x+a) belongs to S, where core6 removes all factors 2 and 3."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# All-scale uniqueness of a terminal input anchor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11491_terminal_anchor_uniqueness/_proof|_proof]]: Author-recorded argument, precise premises, and exact computational reduction.

***

This bounds actual integer boundary ambiguity at every scale. It does not
assert that an anchor exists. The threshold is sharp: at `x=181439`,
`x+82=83*3^7` and `x+1=35*2^6*3^4`.

The proof consumes Bugeaud–Laurent's published Theorem 3 and an exact finite
merge; it uses no external Collatz verification bound.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. The proof records its external premises and finite reductions.
Run the shared exact evidence from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/native_boundary_occupation/evidence/main.py
```

The [evidence contract](../../../research/g0_cycles/native_boundary_occupation/evidence/_index.md)
states coverage and limitations. Passing it does not verify the analytic proof
or its published premises.

## Roadmap

The stated proposition has a complete author-recorded argument in
[_proof.md](_proof.md). The
[[research/g0_cycles/native_boundary_occupation/_index|research sketch explains its role and the remaining output supplier]].
