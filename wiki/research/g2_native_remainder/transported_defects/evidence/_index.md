---
name: research/g2_native_remainder/transported_defects/evidence
title: Exact evidence for transported defects and prices
desc: Optimization-safe finite replays of native returns, actual coupled credits, state-dependent recodings, original-price barriers and restricted arithmetic controls.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for transported defects and prices

[[research/g2_native_remainder/transported_defects/_index|..]]

[[research/g2_native_remainder/transported_defects/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/g2_native_remainder/transported_defects/evidence/main.py

The full and quick modes have identical coverage. Expected runtime is under
one minute with less than 4 GiB memory. The implementation uses integer and
Fraction arithmetic and resolves retained native-return helpers by their
repository paths. Constants and witnesses are reconstructed in the helpers;
no private working paths, cached success files, or network inputs are needed.

The entry point uses the shared Checker and exits nonzero on every failed
obligation, including with Python optimization. Its four checks cover:

- All raw count/height/gain triples and the complete 17/291/1612-edge
  return graphs, exact direct transports and the smaller banks for 28/448.
- Literal one-symbol recodings, the specified family through anticipation
  eight, and every dyadic scale below 17/32 with anticipation one through
  five, using necessary period filters followed by full exact constraints.
- The actual source-switch carry, sharp rational exits, nonrepeating
  forcing and its rational/repetition controls, the single 945-letter
  formal-word lift and its failed binary-source coupling, finite-period
  evasion, ternary bridge lifts, source retracing, and run-price ceilings.
- Every internal exact obligation, with no capped case accepted as an
  infeasibility result.

The raw arithmetic tests also reconstruct correlated scalar cells, the
five Thue-Morse prefix originals, and both additional language dictionaries
and their constant-tail shadow inequalities. Detailed disposable results
go only to the ignored output directory.

These are author checks. The
[[research/g2_native_remainder/transported_defects/_index|owning argument]]
separates their finite coverage from the analytic proofs of L9156–L9161
and the open infinite renewal. The checker proves no K-sign theorem,
infinite ordinary realization, arbitrary-H2 extraction, or claim beyond
the stated denominator grids.

`util/README.md` describes the files in `util/`.
