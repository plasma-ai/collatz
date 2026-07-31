---
name: harness/README
title: BARRIER and STEPCL second-cycle harness
desc: |
  Bounded rerun commands and disjointness notes for the exact BARRIER and
  STEPCL reproduction, carrier, and evidence-mutation legs.
tags: []
sources: []
created: 2026-07-31T16:35:40Z
updated: 2026-07-31T16:35:40Z
---

# BARRIER and STEPCL second-cycle harness

Every leg is standard-library-only and uses exact integer arithmetic.

## Lot A / BARRIER

From the repository root, after extracting the commissioned pin into
`.fractal/main.collatz.research.verify_cycle2/tmp/pin`:

```sh
.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_a_scaling \
  --steps 4096 --max-k 32

.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_a_docket_presence \
  --artifact-root .fractal/main.collatz.research.verify_cycle2/tmp/pin

.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_a_coverage_mutation \
  --artifact-root .fractal/main.collatz.research.verify_cycle2/tmp/pin \
  --scratch-dir .fractal/main.collatz.research.verify_cycle2/tmp \
  --ghost-steps 2000 --census-n 1000000
```

The scaling leg constructs one normalized recurrence and transports it across
all checked moduli; it does not select controls by the author's forward
`F^k` probe. The presence leg first authenticates the page and driver digests,
then scans the complete four-file Lot A tree. Its failing input is a repaired
artifact containing the docketed preamble.
The coverage leg changes the exact-five theorem sentence to false exact-six
prose in a temporary copy and demonstrates that the full author driver still
passes; it is an adversarial mutation audit, not the disjoint reproduction leg.

## Lot B / STEPCL

From the repository root, after extracting the commissioned pin into
`.fractal/main.collatz.research.verify_cycle2/tmp/pin_b`:

```sh
.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python -B \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_b_cyclic_q

.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python -B \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_b_docket_presence \
  --artifact-root .fractal/main.collatz.research.verify_cycle2/tmp/pin_b

.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python -B \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_b_prune_mutation \
  --artifact-root .fractal/main.collatz.research.verify_cycle2/tmp/pin_b \
  --scratch-dir .fractal/main.collatz.research.verify_cycle2/tmp/execute
```

The author computes quotient orders by forward power cycling, walks a fixed
Stern--Brocot spine, merges PRUNE congruences iteratively, and factors by
per-value trial division. The first-cycle verifier used determinant-normal fan
generation, breadth-first subgroup closure/cardinality, exhaustive lane
residues, and Miller--Rabin/cofactor tests. `lot_b_cyclic_q` instead uses a bulk
smallest-prime-factor sieve, primitive-root coordinates, and baby-step/giant-step
discrete logarithms. Those three routes cannot share a q-stopping,
subgroup-closure, fan-generation, CRT-merge, or primality-test bug.

The cyclic leg's failing inputs are `--control bad_q`, `bad_divisor`, and
`bad_twist`. The carrier leg authenticates the complete six-file tree; adding a
transport carrier (`--control inject_transport`) or correcting the shift scope
to the sole source's 3+3 steps (`--control repair_shift_scope`) makes it fail.
The PRUNE mutation deletes all deep rows yet reproduces a status-zero author
run; `--control add_gate` inserts the missing 38-row gate and makes the same
mutation fail.
