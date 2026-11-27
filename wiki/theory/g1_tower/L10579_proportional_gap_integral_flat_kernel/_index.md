---
name: theory/g1_tower/L10579_proportional_gap_integral_flat_kernel
desc: "Exact source-kernel completion separates finite constant-image divisors from the unresolved joint constant and coefficient price."
tags: []
sources: []
id: L10579
statement: "For h6,a3,eta1, the five direct formal source equations have polynomial kernel minimal indices fourteen repeated65 times, fifteen repeated5 times and nineteen repeated5 times. The two shifts of the full degree14 kernel span rank130; their coefficient lattice enlarges by 2^17*3^12*224047^56 to the full integer lattice in that rational span. The full degree15 integer kernel has rank135 and constant-image generators 5*3^16,10*3^18,2^8*5*3^25 at gaps1,36,72. A retained degree15 gap36 input has nonzero integer constant, total input norm below2^323, exact constant-tail dominance, and primitive original-bank valuation816 and pair bit-height1089. These are finite results, not a cofinal useful-height estimate."
status: proved
tier: 0
depends_on:
- L10563
- L10576
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T20:49:48Z
---

# theory/g1_tower/L10579_proportional_gap_integral_flat_kernel

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10579_proportional_gap_integral_flat_kernel/_proof|_proof]]: Exact source-kernel completion separates finite constant-image divisors from the unresolved joint constant and coefficient price.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
review, proof of the fixed-tape exclusion, or strict-keystone classification
is asserted. The finite clauses have only their stated domains.

[[theory/g1_tower/L10579_proportional_gap_integral_flat_kernel/_proof|The proof]] gives the complete argument, dependency roles,
controls and limits.

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --integral-selection-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] states the exact
inputs, reconstruction, arithmetic and selectable finite parts. The full
check takes about five to eight minutes and does not test a cofinal height theorem.

## Roadmap

The stated auxiliary result is complete at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|The integral-selection sketch]] keeps the
nonzero-constant coefficient-height supplier open and states the tested
coordinate continuation.
