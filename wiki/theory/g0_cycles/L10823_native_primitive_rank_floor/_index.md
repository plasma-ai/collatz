---
name: theory/g0_cycles/L10823_native_primitive_rank_floor
desc: "A guarded positive native cycle attains a complete primitive-rank floor at forcing 14303."
tags: []
sources: []
id: L10823
statement: |
  For S_c(x)=(3x+c)/2^v2(3x+c) on positive odd integers, put
  R(e)=(sum(e)-len(e), number of entries of e greater than one),
  ordered lexicographically on the primitive exponent word of a cycle.
  At c=14303 the word (3,2,4,1,1,1,1,1,5,1,1,1,1,1,1,1,1)
  is an actual primitive integer cycle wholly above c, with R=(10,4),
  minimum 629281>33c, and exponent density 27/17<8/5.
  No positive integer S_14303 cycle wholly above 14303, of any period,
  has primitive rank strictly smaller than (10,4). Thus the extension
  to all positive native forcings of a strict primitive-rank supplier
  is false even with these minimum and density guards. No assertion
  about ordinary forcing c=1, or minimum or maximum descent, follows.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:00:00Z
updated: 2026-10-29T11:15:22Z
---

# theory/g0_cycles/L10823_native_primitive_rank_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10823_native_primitive_rank_floor/_proof|_proof]]: Complete period and count reduction for the forcing-14303 primitive-rank floor.

***

**Standing.** Author-recorded proof, tier 0. The finite eliminations have
exact executable evidence; no independent review or formal verification
is asserted.

The [_proof.md](_proof.md) bounds every possible lower-rank period,
splits all 34 count cells, and excludes the remaining 4465 high-cut
words. This is a complete native rank obstruction, independent of any
fixed dictionary or height bound.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/_index|ordinary selection argument]]
uses this example to reject forcing-uniform exact descent while retaining
the different ordinary near-return consumer. The source has an old dyadic
phase separator below the forcing, so no claim is made that it survives
every other proposed ordinary-source filter.

**How to verify.** Read the finite reduction and run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/main.py
```

## Roadmap

The stated native floor is complete at author standing. The ordinary
strict-rank supplier remains open and must use structure absent from this
native extension.
