---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/evidence
desc: Exact complete-word, phase, coarsening and joint-center controls with explicit finite scope.
tags: []
sources: []
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/evidence/main.py
```

Allow several minutes for the full mode. `--quick` omits the complete
potentially-cheap center cover and the fresh-center scans; it still replays
all phase sources, placed bursts, signed cycles and the coarsening witness.
The driver uses Python integers and Fraction. Floating values describe or
rank exploratory candidates; the floor and saving comparisons are exact.
Every arithmetic guard uses Checker and remains active under `python -O`.
Disposable output goes to `evidence/output/`.

Inputs are the explicit source formulas and finite domains in the utility
modules, plus the retained paths in `assets/monotone_0_1.json` and
`assets/monotone_1_1.json`. Those assets are finite beam discoveries; the
driver checks every retained edge, bank, phase witness and toll floor.
It does not infer exhaustive path exclusion from beam depletion. To rerun
that exploratory search, invoke `evidence/util/monotone.py` with `0 1` or
`1 1`; it writes only to output.

Full mode checks 94 sources 2^d-1, 3<=d<=96, their 5,002 nonabsorbing
edges and 13,310 consecutive group pairs; the exact main-case cover at
the stated fixed cut; the fixed-phase placed bursts; the eight partitions
of the four-edge counterexample; signed controls; 5,318 terminal-removal
pairs with 5,314 nonsaturated formula checks and four saturated cases;
and 139,407 fresh joint-center pairs at the documented cuts. Counts are
coverage checks, not evidence of a cofinal assertion. The driver also
retains exact best witnesses with both rational heights and the full gcd.

The proofs of L3810-L3812 are algebraic or use the explicitly stated
fixed-dimensional external theorem; this finite checker is not a proof of
an asymptotic extension. L3813's counterexample is completely checked.
Seed seven is replayed as an admitted ordinary source. No control is
promoted to an infinite H1 realization or a solution of the target.
