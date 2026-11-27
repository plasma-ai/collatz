---
name: theory/g0_cycles/nonlinear_supported_generation/L9098_supported_descending_paths
desc: "Two fixed ordinary donor paths pay six class-escaping target rows and a smaller global path minimum, but fail supported continuation."
tags: []
sources: []
id: L9098
statement: |
  The fixed 35-row and 46-row ordinary positive unit-3 source paths defined
  in the residue_transfers evidence assets scaled_path.json and rounded_path.json
  pay, on their own prime support with 2 and 3, every state of the targets
  (1855,2783,4175,6263,9395,14093,5285) and
  (9601,7201,5401,4051,6077,2279,3419), respectively.
  Their source/target global path minima are (2639,1855) and (5761,2279).
  Each of the six target literal row classes escapes the F2-span of all
  original source row classes. Rational valuation dictionary ranks increase
  35 to 40 and 46 to 52. The last six source rows and target rows have equal
  row and exponent counts. Their product ratio is respectively 1 and
  55329677/55311361; the latter correction is supported and has zero
  2- and 3-valuations. The forced next target states are 991 and 5129;
  respectively prime 991 and both primes 23,223 are absent from the fixed
  source support. Thus neither target extends to an ordinary cycle on that
  support. No source in this proposition is periodic.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:26:18Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9098_supported_descending_paths

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9098_supported_descending_paths/_proof|_proof]]: Proof and exact scope of L9098.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
retained exact evidence establish the stated scope at author standing.
No independent verification or solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/residue_transfers/_index|residue-transfer sketch]]
explains how this result changes the cyclic selection problem and what
remains missing.

## How to verify

Read the proof and the
[[research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/_index|exact evidence domains]].
From the repository root run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/main.py

The finite replay is not a universal cycle selector or an independent review.

## Roadmap

The proposition is closed at author standing; its role toward L526 remains
conditional on the open ordinary cyclic source construction.
