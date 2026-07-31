---
name: harness/README
desc: Reproduction commands, arithmetic discipline, and algorithmic disjointness for the wave-5 verifier harness.
tags: []
sources: []
created: 2026-07-31T12:00:00Z
updated: 2026-07-31T09:47:52Z
---

# harness/README

Extract the frozen target paths from commit
`078a0492eb6911dc3263b4f392ff34aa1f0e526e` into
`.fractal/main.collatz.research.verify_wave5/tmp/artifact`, create the
scratch venv at `.fractal/main.collatz.research.verify_wave5/tmp/venv`, then
run:

```sh
.fractal/main.collatz.research.verify_wave5/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_wave5/memory/harness/run_all.py \
  --artifact-root .fractal/main.collatz.research.verify_wave5/tmp/artifact \
  --results-dir .fractal/main.collatz.research.verify_wave5/memory/harness/results
```

Arithmetic is exact: Python arbitrary-precision integers and
`fractions.Fraction`; no floating-point value decides any verifier result.

| Lot | Author route | Verifier route | Disjoint bug class |
|---|---|---|---|
| A/KAPPA | affine block composition and periodization | literal bit-position expansion and one common-denominator sum | no shared block-composition or exponent-index routine |
| B/WELD | coset-orbit enumeration | one modular power and forward digit recurrence | no shared coset enumeration/cutoff |
| B/MINGAP | forward program generation and signature refinement | reverse generation and greatest-pair deletion | no shared partition-signature update |
| C/FIFTH | offset-first multiplier loops | global smooth-witness generation, then backward distribution to offsets | no shared per-offset bound |
| D/DICHOTOMY | Lagrange--Gauss reduction | Minkowski-certified direct residue-box scan | no shared reduced-basis routine |

The A and D legs contain mutations that expose artifact defects. The C leg
rejects a false first-cell argmin. B compares independently regenerated exact
objects against the frozen certificates.

Check the report skeleton, all four complete (a)--(e) inventories, and the
full verdict words with:

```sh
.fractal/main.collatz.research.verify_wave5/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_wave5/memory/harness/report_contract_check.py \
  .fractal/main.collatz.research.verify_wave5/memory/report_wave5.md
```

***
