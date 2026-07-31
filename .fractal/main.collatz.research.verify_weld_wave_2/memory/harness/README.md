---
name: harness/README
desc: |
  Runnable exact-arithmetic verifier legs for the frozen WELD, PERTIF, and
  MINGAP lots.
tags: []
sources: []
created: 2026-07-31T00:49:02Z
updated: 2026-07-31T01:41:07Z
---

# harness/README

All mathematical reproduction legs use Python arbitrary-precision integers
and, where rational values are needed, `fractions.Fraction`. Lot C additionally
evaluates one Python `/` expression solely to exhibit that the frozen author's
purportedly all-exact checker in fact creates a `float`; that probe carries no
mathematical comparison.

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

## Lot C / MINGAP

Rerun from the repository root:

`python3 .fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_c_disjoint.py`

The author's two minimizers use forward full-signature refinement and
all-pairs greatest-fixed-point deletion. This leg reads the pinned \(U_2\)
table in memory through `git archive`, ignores its supplied block labels,
constructs reverse transition indices, and propagates queued predecessor
splitters. It also expands the modulus-1 identity as an integer polynomial,
derives the six-phase slope table from exponent points, checks the DEC target
divisibility, enumerates the five-observation quotient inventory, derives the
valuation threshold, and tests Corollary G with `fractions.Fraction`.

If `pdftotext -layout` output from Ivanov's thesis is available, pass it as
`--ivanov-text PATH`; optional check C7P parses only the appendix's \(U_2\)
block and compares all 278 commands with the frozen JSON.

The final two checks reproduce the package-level findings: the evidence page
claims exact integers and `Fraction` throughout although its masking checker
uses Python true division, and the legacy five-class helper still carries the
weaker endpoint \(b(P)\ge5\) beside the current \(b(P)\ge6\) checker.

Failing inputs:

- `python3 .fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_c_disjoint.py --expect-b-u2 269`
  makes C6 fail.
- `python3 .fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_c_disjoint.py --expect-height 99`
  makes C9 fail.

Each command prints `RESULT FAIL` and exits 1. The default run performs twelve
named checks, prints `RESULT PASS`, and uses no floating-point arithmetic in
its mathematical reproduction.
