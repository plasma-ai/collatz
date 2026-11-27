---
name: research/g2_native_remainder/terminal_shadows/evidence
title: Exact terminal-shadow evidence
desc: Deterministic rational guard replay, carry and denominator identities, complete ordinary price banks, and exhaustive smaller-source native orbits.
tags: []
sources: []
created: 2026-10-28T13:20:00Z
updated: 2026-10-28T13:37:20Z
---

# Exact terminal-shadow evidence

[[research/g2_native_remainder/terminal_shadows/_index|..]]

[[research/g2_native_remainder/terminal_shadows/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g2_native_remainder/terminal_shadows/evidence/main.py
```

The full run uses at most 4 GiB and takes a few minutes. It needs only the
repository Python environment and the exact inputs in `assets/`.
`--quick` omits the two large price banks and the length 38/44 record
searches; it reports that reduced scope. Checks remain active under
`python -O`. The entry point uses the shared `Checker` and
`evidence_parser`; failed obligations and exhausted computation limits
produce failure, not a passing partial result.

## Checked mathematics

- `util/terminal.py` reconstructs the inverse-prefix rational separately
  from the count/carry formula, checks every actual output parity, the
  adjacent-shadow identity, and nonvanishing denominators on 3540
  prefixes. It completes 999 ordinary pairs and replays 160 native steps
  of the sign and multiplier controls.
- `util/prices.py` checks the finite bound on 7670 prefixes,45150
  ordinary lift prefixes of the positive rational control,20 exact
  rational-cycle formulas,37 negative-count family members, the
  negative-carry family at exponent 19, and the two small sign witnesses.
  Its source 28 pd calculation closes the complete periodic future.
  It also checks 5000 cyclic-tail stopping count identities. Floating
  logarithms in the diagnostic stopping bound are not used as proof
  of any infinite inequality; the proof on L9149 is analytic.
- `util/binary.py` checks 22090 carry-shadow identities,578 changes of
  selected shadows, and 3582 actual output one-run suffixes against the
  carry argument. `util/valuation.py` checks 8930 shadows of 605 binary
  words against the ternary denominator formula.
- `util/bank.py` enumerates all 446 smaller shifted originals below 448,
  closes each complete orbit on the cycle 2,3, excludes 1535 from their
  entire union, and verifies the first later merger at source time 39.
  Its finite exhaustive coverage proves the stated all-native-times
  obstruction; it has no unexamined inverse-length tail.
- `util/price.py` completes both ordinary orbits for all 49999 even
  sources 4 through 100000,400 seeded sources across 32/64/128/256-bit
  ranges, and 200 retained binary record sources. `util/structured.py`
  regenerates 27652 structured inputs through exponent 512 and completes
  those pairs too. Each check follows the pair through four common
  cyclic-tail steps, after which its shadow is two-periodic. No cap is
  counted as a pass. The two banks may overlap.
- `util/records.py` enumerates the exact 10000 smallest positive source
  residues at binary lengths 38 and 44. It uses cyclic sorted subset-sum
  rows and heap expansion, with no fixed truncation of a row. The
  implementation is checked against complete enumeration at lengths 2
  through 10. The full run independently regenerates the first 100
  fixtures at each long length and replays every retained count debt.

All equality, parity, divisibility, height-price and coverage obligations
use exact integers or `Fraction`. Correlations and displayed logarithmic
ratios are descriptive floating-point summaries only.

## Inputs and scope

The two small JSON assets hold triples of ordinary source, binary mask,
and actual count debt. They were selected by the exact record enumerator
and are independently checked by the full entry point. Structured price
inputs are regenerated deterministically instead of retaining a large
discovery output file.

This evidence supports the finite clauses of L9147-L9153 and their
proof identities. It supplies neither GP5 nor any infinite source-paid
height hypothesis. Successful finite orbit completion is not a proof of
Collatz. No external theorem or private runtime input is a premise.
