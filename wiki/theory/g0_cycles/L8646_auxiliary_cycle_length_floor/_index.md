---
name: theory/g0_cycles/L8646_auxiliary_cycle_length_floor
desc: "A guarded complete minimum census and exact logarithm intervals bound compatible nonpure paired 3N-17 cycles."
id: "L8646"
statement: |
  Every nonpure positive ordinary paired cycle of N -> (3N-17)/2^v2(3N-17)
  has all its values greater than 20000000000, where pure means the
  cycle 73,101,143,103 with word 1122. For the compatible class
  17 does not divide N and the count constraints of L8638, its primitive
  odd length satisfies K>=222404, its paired block count is at least 65049,
  and its defect 2A-3K is at least 37792. The first count pair satisfying
  the resulting logarithmic window and congruences is K222404,A352502;
  this is only a permitted count pair, not an existing cycle.
  The complete minimum census and exact interval calculation in the proof
  are computational evidence at author standing, not an all-length exclusion.
status: "proved"
depends_on: [L8638]
tier: 0
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T16:13:43Z
---

# theory/g0_cycles/L8646_auxiliary_cycle_length_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8646_auxiliary_cycle_length_floor/_proof|_proof]]: A guarded complete minimum census and exact logarithm intervals bound compatible nonpure paired 3N-17 cycles.

[[theory/g0_cycles/L8646_auxiliary_cycle_length_floor/evidence/_index|evidence/]]: Exact replay of the stated finite scope of L8646.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

The [[research/g0_cycles/nonone_returns/source_ancestry/_index|source-conditioned ancestry argument]] states the target, the consumer and the remaining gap.

**Dependency roles.** [[theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/_index|L8638]] supplies the compatible auxiliary count constraints and defect16/32 exclusion.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8646_auxiliary_cycle_length_floor/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/source_ancestry/evidence/_index|evidence account]] states the exact domain, arithmetic, runtime and limitations. Finite replays do not prove a uniform closed-source bound.

## Roadmap

The stated result is proved at author scope. The source-conditioned cumulative bound for arbitrary mixed returns remains open in the linked research argument.
