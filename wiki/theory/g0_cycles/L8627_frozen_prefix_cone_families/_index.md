---
name: theory/g0_cycles/L8627_frozen_prefix_cone_families
desc: "Frozen ordinary left prefixes exclude cone exits in four initial-reset classes and an unbounded internal-reset family."
id: L8627
statement: |
  For native positive ordinary paired paths from a crossing seed, the bound
  M<4^e holds at every subsequent negative-carry state of debt e in each of
  these cases: (i) the first negative state has the form and admissible phase
  and debt residues of L8626, with (qprime,C) equal to (T,1), (T,4), (O1,2),
  or (B,7), including the positive-seed small cases listed in the proof;
  (ii) the seed is (d,(2^d-101)/17,B,B), d=12+8r, r>=0, and its first two
  rows are (1,1),(1,2). The bound covers every native continuation in the
  paired grammar, not only a periodic left continuation.
status: proved
tier: 0
depends_on: [L8626]
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:31:06Z
---

# theory/g0_cycles/L8627_frozen_prefix_cone_families

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8627_frozen_prefix_cone_families/_proof|_proof]]: Frozen ordinary left prefixes exclude cone exits in four initial-reset classes and an unbounded internal-reset family.

[[theory/g0_cycles/L8627_frozen_prefix_cone_families/evidence/_index|evidence/]]: Exact arithmetic replay for L8627.

***

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md).
The scope is the stated native ordinary families or symbolic inverse stage.
No universal seeded bound or nontrivial-cycle exclusion is asserted.

Use the native odd map $F_a(x)=(3x+1)/2^a$, where
$a=v_2(3x+1)$, and the paired fragment phases
$B\xrightarrow{1}O_1\xrightarrow{1}O_2$,
$B,O_1,O_2\xrightarrow{2}T$, $T\xrightarrow{2}B$.
For an actual pair $Y=2^dX+L$, one simultaneous row has
$d'=d+a-b$ and $L'=(3L+1-2^d)/2^b$.
A crossing seed has $d\ge3$, positive odd $L$ and $3L+1<2^d$.
All paths below have strictly positive intervening debts. An ordinary
open pair is not a closed source, and does not supply either half-conductor.

The [[research/g0_cycles/nonone_returns/seeded_resets/_index|reset analysis]] explains the use in the open
[[theory/g0_cycles/L8625_seeded_debt_height_bound/_index|seeded cone bound]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8627_frozen_prefix_cone_families/evidence/main.py
```

The shared [[research/g0_cycles/nonone_returns/seeded_resets/evidence/_index|evidence account]] states the exact
domains and dependencies. Finite replay checks the formulas and witnesses;
only the symbolic proof supplies all-parameter quantifiers. Typical runtime
is under a few minutes.

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/nonone_returns/seeded_resets/interfaces|remaining mixed reset interfaces]] and arbitrary
source-conditioned first exits remain open.
