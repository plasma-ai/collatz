---
name: theory/g0_cycles/L8630_inverse_paired_precision_stages
desc: "Complete inverse paired stages at debt six and at odd debt retain one continuing R2 boundary."
id: L8630
statement: |
  Use native paired carry states and inverse paths through strictly positive
  debt. Let d>0, Q>=1 and u be integers, c=2^d-1, and
  M=(Q*3^u-73c)/17 a positive odd integer. If either (a) d=6 and u>=26, or (b) d>0 is odd, u>=4,
  and M4=(64Q*3^(u-4)-73c)/17>0, every inverse branch from (d,-M,B,B)
  either terminates at negative carry or reaches (d,-M4,B,B).
  Stopping at that continuing boundary, case (a) has exactly 125 symbolic
  states, debts 6 through 10 and maximum depth 25; case (b) has sixteen
  phase states at unchanged debt. This does not assert termination once
  the precision drops below the stated window.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:31:06Z
---

# theory/g0_cycles/L8630_inverse_paired_precision_stages

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8630_inverse_paired_precision_stages/_proof|_proof]]: Complete inverse paired stages at debt six and at odd debt retain one continuing R2 boundary.

[[theory/g0_cycles/L8630_inverse_paired_precision_stages/evidence/_index|evidence/]]: Exact arithmetic replay for L8630.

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
uv run --no-sync python -O wiki/theory/g0_cycles/L8630_inverse_paired_precision_stages/evidence/main.py
```

The shared [[research/g0_cycles/nonone_returns/seeded_resets/evidence/_index|evidence account]] states the exact
domains and dependencies. Finite replay checks the formulas and witnesses;
only the symbolic proof supplies all-parameter quantifiers. Typical runtime
is under a few minutes.

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/nonone_returns/seeded_resets/interfaces|remaining mixed reset interfaces]] and arbitrary
source-conditioned first exits remain open.
