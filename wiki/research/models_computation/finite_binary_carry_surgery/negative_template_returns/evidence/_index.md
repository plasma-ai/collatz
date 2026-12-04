---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence
desc: "Exact cyclic guards, height inequalities, denominator censuses, all-exponent pair tests, and literal control witnesses for negative-template returns."
tags: []
sources: []
created: 2026-10-27T23:00:00Z
updated: 2026-10-28T01:35:28Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/main.py
```

The program normally takes a few minutes. It uses exact integers and
fractions, the prepared repository package, and the displayed words encoded
in `main.py`. No scratch files, discovery output, cached success or external
source is read. `--quick` runs the same full input domain.

It checks all six constructions' full original-source residue guards,
class identities, physical output words and equal type. It then checks
every block string of lengths one through ten (2046 strings per family),
keeping positive rational fixed points at their original reduced
denominators. The finite census retains low-minimum failures for the
native -1 construction and never counts denominator clearing as unit
integrality.

It also checks the native -1 endpoint and whole-height prefix constants,
the native -5 prefix criterion, all three-block affine minimum certificates
at their stated thresholds, the alternate-return ordinary window at 42827,
the first-tested longer native -1 return, the literal 4079 path and its
139 residual, and all 24 first-exit ordinary-minimum guards. Controls include
the native 3x-1 and 5x+1 cycles, rational 19/5 and 5/7, terminal repeats,
and scaled offsets.

These checks support the exact constructions and finite claims described
on the mathematical pages. The written proofs supply their infinite
conditional scope. No code here proves universal coverage or certifies
an unsearched catalogue. The separate denominator-thirteen exhaustive
minimum certificate is retained with L8421.

The local helper `util/closed_returns.py`, called by this same entry point,
adds the following full checks:

- L8422: both fixed-content N/P languages, full dyadic/odd guards, the
  incoming-block divisibility, all 66 output-prefix comparisons against
  the specified source row, exact rational extrema and all 254 binary
  block strings through seven blocks for each language. Fourteen in each
  family have positive fixed points; all lower the maximum, and seven in
  the second family lower the reduced denominator.
- L8423: both exact word identities, complete CRT residues, all four
  two-block predecessor identities paying 729, and the coefficients of
  the strict source-peak inequality. The prime-five obstruction is tested
  at block counts 0 through 7 in each coordinate, excluding the empty word;
  the parity calculation in the proof establishes it for every count.
- L8424: both infinite-family affine formulas at every r from 0 through
  40, every full source/output guard at three residue representatives,
  complete output heights at two representatives, and all 13 and 21
  prefix comparisons for C and J. Closed rational controls include the
  full R return and preserve the distinction between emitted total type
  and primitive period. The formulas and monotone-tail proof supply the
  all-r conclusion; the finite range does not.
- The P6/P7 union's guards and exact height thresholds, with three
  complete rational controls whose minima exceed 7/5; the three run-count
  witnesses; the cyclic odd-divisor counterexample at ordinary source 2;
  the input-43 height failure and input-3 terminal-recovery failure; and
  the full expanding-minus-seventeen NPP maximum counterexample.
- Every paid expanding-chart phase on the denominator-thirteen cycles
  at minima 131/13 and 211/13 and the seven listed denominator-551 cycles.
  Each output is followed until its first repetition, with an explicit
  failure on exhaustion. This distinguishes transient images from closed
  images of a possibly smaller primitive period.
- All starts 1 through 165300 at offset 551 and all starts 1 through
  12323600 at offset 30809, terminating at a drop below the start, a
  return, or a repeated row. The exact cycle lists, longest resolution
  counts 142 and 3143, and the offset-551 greatest visited numerator are
  checked against the displayed certificate. No period cap is used to
  exclude a minimum: reaching the protective step/size bound is an error.
- Every pair of distinct cycles in each listed seven-cycle family, at
  all fifteen native negative phases, via the exact core after removing
  factors two and three. This tests every signed smooth exponent between
  those rows, not every possible source or center. The named finite-prefix
  guard transport at numerator 6153 and the invalid determinant sign at
  type (84,53) are also checked.

All dependencies are in the prepared repository environment. All witnesses
are literal exact words, integers and fractions in the pages and helper;
no retained success transcript is used as input. Every failed obligation
records a nonzero exit through `Checker`, including under `python -O`;
unresolved or oversized orbit computations raise an error. The original
entry point also checks the signed, multiplier-five, rational, terminal and
scaled-offset controls. These are author checks, not independent reviews.
