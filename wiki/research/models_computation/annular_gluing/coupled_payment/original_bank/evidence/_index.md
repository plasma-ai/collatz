---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/evidence
title: "Exact original-bank and comparison evidence"
desc: "Finite integer and rational checks of unit payment, native dictionaries, coefficient-height obstructions, module reduction, root guards and unchanged reuse prices."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:34:49Z
---

# Exact original-bank and comparison evidence

[[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/main.py|main.py]]: ...

***

This is author evidence for the
[[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|conditional original-bank sketch]] and its linked claim
pages. It awards no independent tier and proves none of the uniform open
inputs. The default and --quick modes run the same finite suite:

```sh
uv run --no-sync python -O wiki/research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/main.py
```

The code uses Python integers and Fractions, python-flint for exact
polynomial/lattice arithmetic and z3 for bounded integer infeasibility
checks. It is single threaded and uses less than 4 GiB; allow several
minutes on one core. Paths resolve from the entry point. Every failed
obligation returns nonzero even under -O; solver timeouts fail the stated
finite-minimum coverage. Disposable JSON goes only under ignored output/.

## Domains and witnesses

- **Original-bank construction.** All 33 distinct required originals are
  replayed through 1: 9,27,41,63,3739; m_k=(2^(6k+2)-13)/9 for
  1<=k<=24; the four residues -19/11 modulo 2^d, d=8,16,32,64;
  and 14038596381612258492094717403681371. There are 10142 actual
  transitions and 9131 changes of center gross mass. Each compatible
  center, affine identity, matched liability and exchange uses its original
  m and K_SR. The unit inequality is also checked for all 1023 odd
  m from 3 through 2047. These checks include the renewed returns from
  27 and 41 and the retained 112 shadows.
- **Native dictionaries and joint fibers.** All 256 length-eight words
  in each of the 9/8 and 2187/2048 languages are checked by literal
  shortcut parity and integer endpoints. All 10142 required prefixes
  check the exact source/endpoint joint fiber. The guarded nonbalanced
  40-digit word, its rational interval and all 41 integer states are
  reconstructed. Four native cycle controls are followed until insolvency.
- **Carried dividends.** The 42 existing word/source witnesses at
  the sibling binary-clock `evidence/assets/height_minima.json` and 24
  deterministic binary samples of lengths 8 through 48 from seed 395
  give 850 checked sequence identities. This suite uses the 42 sources
  as witnesses and does not reprove their minimality. The 71/gf, h19 and
  p10/N84 degeneracies are also recomputed; the h19 pair price remains
  insufficient and is not relabeled as a successful supplier.
- **Future-row profiles.** `assets/future_rows.json` retains actual
  attained coefficient rows on those 42 words and the 17 legal digits
  after the first block of the 18-block original. Every annihilated
  window, first failure, exact 2-adic valuation and rational price is
  replayed. LLL discovered these rows but supplies no minimum-height
  warrant. A separate exact integer search on K=N-1,d=floor(3K/4)
  certifies 41 minima of heights 1 through 4, with two structural
  exceptions. It does not justify extrapolating that bound.
- **Height-four obstruction and repair.** `assets/height_four.json`
  contains the literal 256-digit word and its 1798-bit native source.
  The checker enumerates 74113 coefficient vectors of norm at most 2
  and proves their images distinct. `assets/saturated_rows.json` keeps
  the height-106 future row and full-word pair of heights 156,147;
  their exact coefficients are checked directly. No search transcript or
  stored success label substitutes for these witnesses.
- **Uniform-height obstruction.** `assets/code_word.json` keeps the
  GF(2^13) generator, literal 4096-digit reciprocal word and one native
  original. The field, 128 consecutive roots, degree 832, reciprocal,
  congruence and all 20480 odd valuations are rebuilt. The distance
  lower bound is the Vandermonde argument in
  [[theory/models_computation/annular_gluing/L9320_uniform_bounded_comparison_height/_index|L9320]], not an exhaustive weight search. This finite
  body is checked solvent under its own original K_SR.
- **Module and weighted price.** Forty-seven words test the full
  polynomial-module determinant, row-reduction measure, predictable
  degrees and evaluated rank: minimizer lengths 4 through 42, the
  height-four word, zero and alternating words, delayed overlaps and
  last-digit perturbations. Six spaces have rank one, 41 rank two.
  All 88 eligible nonzero rows satisfy their weighted source price. The
  256-digit word has degree-128 basis rows outside the old height box;
  both weighted lower bounds have floor(log2) 525, below the actual
  1798-bit source. This is finite adaptive-price evidence, not an
  asymptotic price estimate.
- **Root and positive-realization tests.** Exact reconstruction of binary
  seeds at orders 7,8,9,10 yields 774,1648,4074,8716 tested survivors.
  All 15212 pass the integer radius-4/5 certificate and sign guard.
  These are finite cases, not universal root exclusion. The delayed
  families p=10,20,32,64 and boundary N=4r+1 examples are checked;
  positive graph realizations at p=10,20,32 give native sources of
  594,1155,1827 bits, with all literal odd valuations and one-bank body
  payments. The nonnegative-recurrence specialization checks 1554 small
  cases, of which 282 survive. A short negative generator outside the
  guard has value -173057553/95377903 and is checked as a limitation.
- **No replenishment by shifting.** On the same native sources, and on
  a changed last digit of the p10/N84 word, the checker verifies exact
  invariance of the dividend quotient and weighted source bound. In
  the changed-tail case the valuations are 581 before and 588 after
  one shift. A separate all-one fixed source y=-1 has zero dividend,
  checking the need for positivity in the native consumer.

The sibling binary-clock comparison suite, whose command is recorded on
[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/_index|its evidence owner]], retains the
basic short-relation, root-removal and quadratic-continuation tests.
The present suite does not recertify every older exploratory search.
Bounded searches for general negative generators were inconclusive;
they supply neither positive evidence nor a refutation of a uniform input.
