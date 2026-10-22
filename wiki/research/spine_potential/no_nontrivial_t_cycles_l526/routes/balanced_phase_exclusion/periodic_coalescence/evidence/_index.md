---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/evidence
desc: |
  Exact current-endpoint construction tests, one-to-three-period traces,
  finite certificates for separator renewal, basin-kernel constructions,
  bounded-clock obstructions and literal signed and rational controls.
tags: []
sources: []
created: 2026-10-21T21:00:42Z
updated: 2026-10-21T21:00:42Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/evidence/main.py
```

The driver uses exact integers and `Fraction`, the shared `Checker` and
`evidence_parser`, and elementary functions from the public L973 evidence
file. It needs no private files, network or external data, writes nothing
and normally takes under ten seconds. The default runs all checks; there
is no reduced mode. Run L973's own driver separately for that claim's
finite parameter domains.
Run L974's own driver separately for the kernel-transfer construction
and its complete stated finite domains. The route driver loads
`util/basin_kernel_checks.py` for the additional controls below.

Coverage consists of:

- The literal transition with signed differences and a check that omitting
  the one changes it; trivial `10`, signed `-17` and transient `3` clocks.
- Exact first-hit paths for starts `1..27`, the signed `369/368` repair,
  all six strict and enlarged `63/62` suffix cuts, rational fixed points
  and differing rational minima, divided local candidates `3/5` and `9`
  with their actual extra odd step, and the doubling-trap family at
  `d=1,3,43,45,61`.
- All nine rows of the rational safe-selector trace, including every
  intermediate shortcut maximum and both clocks through three periods.
- The complete nine-boundary forward certificate for arbitrary-clock
  smaller separator returns, including the three terminal cycles. The
  written deterministic-tail argument extends this finite certificate
  to every clock in exactly that finite boundary set.
- Three current-endpoint padding steps for both the rational and trivial
  controls, without resetting the current endpoint.
- All 26 choices at the first separator of `1^42 0^25 1^2 0^2`, all
  three single transfers at the next separator for each accepted choice,
  and the complete inverse-prefix trees allowing at most two even
  branches before five odd branches. The latter rejects every next
  word with 42 odd and two even steps, including overlapping placements.
- The first three formal binary-kernel levels, without equating formal
  representatives to distinct actual basin functions. The parity tails
  of all-one residuals `3^e-1`, `e=1..32`, are distinguished at the
  exact binary valuation of each pair's difference.
- Return-identity residue graphs for moduli `1..128`, the offset-five
  nonconstant periodic partition modulo five, and all displayed literal
  return and first paired-recursion identities for `n=0..256`. The
  uniform rigidity result is L975's proof, not this finite residue test.
- Four disjoint cycles of the numerator map with offset five. Every
  positive numerator below 23 is walked to one of the other three
  cycles, proving the stated `23/5` basin minimum. The phase-only
  quotient fails at starts `482` and `12416`, with 21 and ten actual
  shortcut steps to disjoint cycles. No unknown basin value is guessed.
- Cycle lifting at the integer trivial phase and rational `23/5` phase,
  with levels `3,4,5` and lifted arguments `0..17`. The exact paired
  six-step recursion uses coefficient pairs `(1,1),(3,1),(2,7)` at
  arguments `1,2,11`.
- The positive pair `3*2^(H+2)-5,3*2^(H+2)-4` for
  `H=0..64,127,256`, including its signed reference trajectories,
  both odd counts, positivity and every pair of clocks through `H`.
  The written divisibility argument proves the unbounded family.
- Backward saturation from `{1,2}` through depth ten, with witnesses
  distinguishing the specified binary kernel states. The three-state
  powers-of-two limit is checked through argument 2048 as a separate
  non-invariant control of the invalid finite-approximant inference.
- The unit order of two modulo `3^k`, `k=1..6`, and 635 binary
  classes for endpoints `1,5,7,11,23` at depths `0..6`. Two actual
  predecessors are constructed in each class with complete paths to
  the prescribed endpoint and a strictly larger second origin.

The separator control fails before its first full period; the test does
not replace that failure with a reset and pretend to have checked later
periods. Short-run and missing-block complements remain open. These
finite controls do not prove positive integer cycle exclusion, a total
inverse selector, a bound on a whole integer past, or finite kernel of
an actual cycle basin. The rational offset-five controls do not refute
an integer-specific theorem with literal offset one. The analytic
nonshortening theorem is a written proof, not inferred from a finite scan.

Every stated witness is recomputed from the exact inputs in `main.py`
and its local helper.
Wrong endpoints, parities, carries, clocks, residues, omitted branches or
wrong maxima make a check fail. Any failure exits nonzero, also under
`python -O`; no success cache is read.
