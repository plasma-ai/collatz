---
name: research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence
desc: >-
  Portable exact words, cubic and column-choice certificates, native controls and finite-domain replay for sparse cyclic minors and phase quotients.
tags: []
sources: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:15:54Z
---

# research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence

[[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/main.py
```

The default run checks every retained certificate and the declared earlier
finite minor families. Expected runtime is several minutes. `--quick`
omits only those earlier discovery censuses; it retains all three cubic
identities, quartic borders, paid bases, native controls, complete phase
closure, offset counterexamples, full norms and repetition first tests.
All arithmetic is exact integer/Fraction arithmetic or symbolic polynomial
arithmetic using the repository's SymPy and python-flint dependencies.
The `Checker` reports failures with a nonzero exit, also under `python -O`.
No saved success output is a premise.

## Inputs and coverage

The first source word is read from the committed L2171 fixture; the second
from the sibling `minimum_rooted_repairs/evidence/assets/modified_cycle.json`.
Both are rotated to their actual minimum, except the explicitly stated
subgroup walk uses the first word's stored orientation. The third input,
`assets/third_cycle.json`, is an exact word found by a deterministic
seam-only word probe. Its role is a retained witness, independently checked
from its rows; replaying its discovery is unnecessary. The generator is
available in `util/repetitions.py` if a new exploratory sample is wanted.
`assets/column_choices.json` retains the three integer basis choices as
inputs; the checker recomputes their cofactors, coefficients and content.

The input validator reconstructs $D,S$, every label and closing row,
the minimum, distinctness, dimensions, declared contexts and seam-only
first contraction. Symbolic free-root substitution and independent sparse
cofactors check the same three cubic identities. Integer gcds give full
fixed divisors rather than sampled divisibility. Literal $q^3$ clearings,
negative unit sources, positive $3x-1$ through $5,17$ and positive $5x+1$
through $13,17$ keep every native multiplier and forcing cost.

The tests also reconstruct both context-extension orders, all $36$
two-block comparisons, the $27$ prefix, both adjacent transfers, every
phase's moving-modulus quotient equation, the full shifted-clock sum and
the three ordinary excursion controls. The sharp affine ceiling and the
general cofactor, algebra and recurrence theorems use their written
proofs; finite arithmetic does not prove a uniform source supplier.

The shared evidence supports
[[theory/g0_cycles/L2962_sparse_green_cofactors/_index|the sparse cofactor and canonical cubic identities]],
[[theory/g0_cycles/L2963_three_cubic_context_certificates/_index|the three finite context certificates]],
[[theory/g0_cycles/L2964_paid_affine_column_basis/_index|the paid basis instances]],
[[theory/g0_cycles/L2965_mixed_context_phase_quotients/_index|the residue and quotient controls]], and
[[theory/g0_cycles/L2966_full_cycle_quotient_algebra/_index|the full-algebra comparisons]].
It supplies author checks, not independent review, a verification tier
upgrade or a proof of L526.
