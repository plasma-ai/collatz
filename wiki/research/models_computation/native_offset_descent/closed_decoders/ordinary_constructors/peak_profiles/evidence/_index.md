---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence
title: "Evidence for peak profiles and grouped integer recovery"
desc: "Exact selected transducers, all-production envelopes, normalized quotient identities and the fifteen-phase anchor bound."
tags: []
sources: []
created: 2026-10-29T07:48:47Z
updated: 2026-10-29T07:48:47Z
---

# Evidence for peak profiles and grouped integer recovery

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence/main.py
```

The default runs every retained check. It uses exact standard-library
integers and fractions and the repository Checker, normally in
under a minute and below 1 GiB. There are no cached success records,
private paths, external datasets or discovery-search dependencies. Every
obligation remains active under `python -O`; failure exits nonzero.

- `util/profiles.py` reconstructs L9716 and L9717: both counts, four rows
  per constructor, coefficient denominators, positivity, every source
  and target production, exact entry maxima, the fifteen- and fifty-seven-run
  envelopes, and strict native rational fixtures. Fixed word constants
  and states are explicit inputs in this module.
- `util/selector.py` reconstructs the L9718 conjugation, residue action,
  ordinary peak CRT and denominator reductions. Every split through
  h=32 and every grouping gcd through g=64 calibrate the all-parameter
  proof, with test inputs 1,10,13,4235,K_g, every grouped denominator,
  every prime-power factor and thirteen times each factor plus ten.
  A specified positive ordinary finite segment misses the h=2 gate;
  its checked failure to close prevents its use as an ordinary cycle.
- `util/anchors.py` checks the fifteen literal 3u+13 equations and exact
  valuations, nonrepetition, and the charged production for all fifteen
  rotations in L9719. It does not classify all possible anchors.
- `util/controls.py` replays both signed cycles, the coefficient-five
  cycles and the 33-to-17 state chain, terminal repetitions, and the
  opposite-height 1319/6005 fixtures. The unchanged new rows fail under
  coefficient five; its literal P/Q positive-cycle domain is empty and
  is not counted as an informative passed control.

The proofs, not finite parameter samples, supply ordinary recovery and
unbounded run or selector quantifiers. All evidence is author evidence;
no independent or formal verification, universal parse, periodic forcing
of a divisibility test or solution of L526 is asserted.
