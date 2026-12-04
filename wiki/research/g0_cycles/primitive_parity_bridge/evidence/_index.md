---
name: research/g0_cycles/primitive_parity_bridge/evidence
desc: "Exact checks for quadratic coordinates, signed transport, phase-gap repairs and full-conductor obstructions."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/primitive_parity_bridge/evidence

[[research/g0_cycles/primitive_parity_bridge/_index|..]]

[[research/g0_cycles/primitive_parity_bridge/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py
```

The entry point uses `tools.Checker`, exact Python integers and `Fraction`;
its checks remain active under optimization. It writes no outputs and needs
no external input or network access. Runtime is several seconds on an ordinary
workstation, and memory is small. `assets/witnesses.json` freezes every source
word and control. `util/exact.py` contains the literal word, quadratic field,
clock and minimum-bound arithmetic.
`util/selection.py` contains the exact transport solver, local mode checks,
actual phase-gap iteration and conductor certificate. Its fixed small
witness words and modular constants are explicit inputs in that helper;
larger inherited words remain in `assets/witnesses.json`.

The finite coverage is:

- Every cut of every rotation of the two principal diagnostics, the other
  frozen rational words and ten signed/multiplier controls; exact odd-step
  valuations, common denominator, half periodicity, full affine forcing,
  quadratic conductor, integrality equivalence and positive-source strip.
- The ordinary context-divisor counterexample through 17 and its corrected
  sharp norm; the localized conductor-sign counterexample on that control.
- Every pair among 53 half phases of the (41,65) word and all 17^2 smooth
  weights with exponents between -8 and 8, with pair reversal accounted for;
  the two fixed repairs on that word; all sixteen signed three-phase
  expressions on the denominator-13 counterexample and its offset repair.
- The long (15,24) strict norm witness, and all its signed three-phase folds
  against the complete 35-word (5,8) target cell.
- Exact minimum bounds for periods 1 through 16 and all eligible odd seeds
  up to 159 for integer 3x+5; this proves completeness of the smaller targets
  used in L2383. Their full coordinate norm classes and split-prime-five
  orientations are checked against the period-17 source.
- Both fixed conjugated reconstructions, all local factors and all 17 source
  and three target rotations for the non-strict-norm example; full target
  recurrence, positivity, nontriviality and original primitive period drop.
- The failed reduced endpoint, the unguarded quadratic five-cycle, the minus
  guarded fixed point, cubic Fourier inversion, varying mass and constant-five
  normalization counterexamples, and all six (3,5) target words.
- Rank-one residue order and transverse conjugate conductor components at
  all rotations of the specified sources and ordinary controls.
- The signed period-three coefficient witness and its literal target rows;
  all 120 primitive (6,10) target words for the fixed source at five,
  including all 30 failures of first-order divisibility; eight precisely
  selected variable-mass necklaces and each of their six target systems.
- The exact single-phase convex-average counterexample to an overstrong
  consequence of the minimum bound.
- Ordinary phase-gap control descents, the two rational period-three
  targets, the complete 14-vertex transient graph on the long source,
  and all 1412 seeds of its stated ternary first test.
- The full modular certificate for L2392: primality, multiplicative order,
  discrete logarithm, all fourteen exponent residues, minimum cancellation
  gap 3109 and the incompatible real bound below 33. The written proof
  extends this finite certificate to arbitrary dyadic exponents and
  arbitrary chains of transients and maximum reductions.
- Exact affine coefficient growth on successful ordinary controls;
  alternate quadratic-divisor row defects; the interpolation and integer
  defect counterexamples; and the stated word-substitution control tests.

This is author evidence for fixed examples and stated finite classifications,
not independent verification and not a universal ordinary-cycle exclusion.
The proofs of L2380, L2381, L2382, L2385 and L2389-L2392 carry their universal quantifiers;
finite examples do not certify those arguments. The ordinary-source selector
needed for the parity bridge remains open.

`assets/README.md` and `util/README.md` describe the files in those
folders.
