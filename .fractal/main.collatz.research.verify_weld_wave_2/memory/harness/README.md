---
name: harness/README
desc: |
  Runnable exact-arithmetic verifier legs for the frozen WELD and PERTIF lots.
tags: []
sources: []
created: 2026-07-31T00:49:02Z
updated: 2026-07-31T00:49:02Z
---

# harness/README

All legs use Python arbitrary-precision integers and, where rational values are
needed, `fractions.Fraction`. No floating-point arithmetic is used.

## Lot A / WELD

Rerun from the repository root:

`python3 .fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_a_disjoint.py`

The author's route generates parity prefixes through the cylinder-carry
recurrence and samples canonical-lift pre-periods. This leg instead enumerates
canonical numerator representatives and inverse residues directly, then checks
the load-bearing refutation by a single modular-exponent and digit-state
certificate. A carry-recursion or random-sampling bug cannot be shared.

Failing input: passing `--expect-counter-x 408327914157482537` makes check A4
fail; passing `--expect-family 249943` independently makes census check A1
fail. Thus the leg is not decorative on either its counterexample or census
surface.

## Lot B / PERTIF

Rerun from the repository root:

`python3 .fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_b_disjoint.py`

The author composes cylinder carries and compares 2-adic residues. This leg
instead composes the shortcut branches as affine maps over exact
`fractions.Fraction`, constructs eventual prefixes by inverse branches, and
uses Brent cycle detection on the exact rational orbit. A carry-formula or
residue-window bug cannot be shared.

Failing input:
`python3 .fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_b_disjoint.py --expect-period 5`
makes check B2 fail, so the leg cannot pass independently of the claimed
periodic witness.
