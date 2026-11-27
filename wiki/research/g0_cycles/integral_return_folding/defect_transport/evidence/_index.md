---
name: research/g0_cycles/integral_return_folding/defect_transport/evidence
desc: "Exact finite transport identities, ordinary guarded paths, mixed recovery windows and bounded carry or bridge searches."
tags: []
sources: []
created: 2026-10-27T18:19:39Z
updated: 2026-10-27T18:19:39Z
---

# research/g0_cycles/integral_return_folding/defect_transport/evidence

[[research/g0_cycles/integral_return_folding/defect_transport/_index|..]]

[[research/g0_cycles/integral_return_folding/defect_transport/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/integral_return_folding/defect_transport/evidence/main.py
```

Default and `--quick` replay the same nine finite probes using integers
and exact fractions. Allow a few minutes and 1 GiB. All inputs are the
explicit words, domains and seed in the retained programs. They regenerate
their results; files under ignored `output/` are never inputs.

- `util/defect_transport.py` checks the general multiplier transport for
  multipliers 3,5,7, run lengths 1 through 8 and three contexts; eight
  ordinary correction witnesses; all 36855 Q-starting P/Q continuations
  of at most twelve blocks at r=0 through 8; and four comparison cycles.
- `util/mixed_recovery.py` tests pure Q runs of lengths 1 through 500 at
  r=0 through 8, and 45000 longer mixed resets from 5000 words of lengths
  13 through 120 generated with seed 591308. The latter is a sample,
  not a complete census of that length range.
- `util/integer_carry_repair.py` generates every positive same-total
  target for P,Q,PJPQ and every edge with both carries in [-128,128].
- `util/carry_cycles.py` checks the complete induced normal carry graph
  on [-100000,100000]; its only directed cycles are the fixed states
  0,1,3. This is not a claim about the unbounded graph.
- `util/one_defect_carry.py` generates all 1287 PJPQ target residues,
  tests the 13069 edges staying in the larger carry interval and
  reconstructs its three closed walks. Two are negative-conductor
  rational controls, and one is an ordinary rotation without saving.
- `util/long_defect_guard.py` replays both following-block guards for
  every j=2 through 64. It then tests all P/Q continuations of at most
  twelve blocks for j=2 through 16: 122865 tests, 8623 resets including
  negative-conductor instances. Reset counts do not establish coverage.
- `util/guard_continuation.py` checks the parameter transitions through
  64, the L_r next-Q rows for r=0 through 64, prescribed exceptional
  carries 5,6,7,8,16,32,64 at r=3,7, and all ordinary source and target
  vertices in the three complete j=2,3,4 windows.
- `util/j1_initial_states.py` tests every one of the twelve simultaneous
  P/Q affine maps on PJPQ followed by every P/Q continuation through
  twelve blocks: 98292 tests, with no exit-saving target.
- `util/j1_bridge.py` tests all P^t Q^s bridges from C_(0,3) to M_j
  with 0<=t<=64, 2<=s<=64, 2<=j<=64: 257985 tests and no target.

Every retained obligation fails with nonzero status, also under optimized
Python. The infinite guard and unbounded-carry arguments are in the
owning mathematical account. The finite failures neither exclude more
general bridges nor settle ordinary closed-cycle recovery. This is
author evidence and supplies no independent verification tier.
