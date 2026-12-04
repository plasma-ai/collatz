---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/lower_degree_selection/evidence
title: Evidence for the lower-degree scalar-image construction
desc: |
  Reconstructs a complete integral scalar-image lattice from 66 short
  order vectors and certifies its first minimum. Checks four paid
  polynomial repairs and the lower-degree rounding boundaries.
tags: []
sources: []
created: 2026-10-21T15:36:00Z
updated: 2026-12-04T04:00:12Z
---

# Evidence for the lower-degree scalar-image construction

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/lower_degree_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/lower_degree_selection/evidence/main.py|main.py]]: ...

***

The entry point is [main.py](main.py). From the repository root:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/lower_degree_selection/evidence/main.py
~~~

The default and quick modes have identical coverage. The exact replay
takes about three seconds, uses one FLINT thread and writes no files.
Dependencies are the Python standard library, python-flint and the
shared tools.Checker/evidence_parser harness. No earlier mathematical
driver, private input or discovery program is imported.

The retained [asset](assets/lower_degree_control.json) contains r=129,
s=194, D_0=226, t=32, the literal 387-bit prefix and 66 integer
vectors. The source is the first 387 bits of the existing
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/normal_index_height|normal-plane obstruction's source]].
The vectors were found by successive unimodular restrictions of the
normalized order equations, with integral lattice reduction between
restrictions. Their discovery is not trusted: this entry point checks
each supplied vector directly, and only needs their rational independence
and boundedness. Integral saturation of this input basis is not assumed.

The 44 checks cover:

- All six possible aligned levels at r=128,...,131: the original
  center, exact row exponent sum, strict box-count comparison,
  determinant-defect allowance, degree and integral-shift budget.
- The complete 387-bit source: cumulative counts, original centered
  factors, all 66 paired numerators, integrality, degree at most 226,
  order at least 388 and rational independence. A pair with a modified
  denominator coefficient fails the order test.
- A rational normal basis reconstructed from the source, with order
  388, both degrees 194, independent leading vectors and determinant
  a nonzero constant times X^388. These properties certify the whole
  order module and its normal index, without trusting its reduction
  algorithm or a determinant value saved by discovery.
- The entire two-dimensional space of scalar maps, evaluated on all
  66 inputs and expressed in Y=2X. Its 2178-dimensional coefficient
  image is saturated using explicit Bezout, content and reconstruction
  identities. Integral reduction retains a checked unimodular change.
  Exact Gauss inequalities certify the shortest nonzero squared length
  and both failed cost bounds, with no floating-point lower bound.
- The actual short family's evaluated rank two and a constructed
  positive finite cylinder with all 1161 individual depths checked.
  These establish the finite control's scope; they do not supply an
  infinite positive source or the eventual forcing line.
- Four one-event polynomial repairs, at r=129 and e=1,2,4,8:
  both short integral input pairs, all order equations, the bilinear
  identity, exact joint C^e quotient, nonzero off-line evaluation,
  degree, contraction and complete multiplier/output budgets. Treating
  X coefficients as Y coefficients destroys the required joint root.

Every obligation is enforced under python -O. The driver recomputes the
scalar-image lattice; its minimum, a cached image or a success log is
not an input certificate. The complete finite lattice lower bound does
not concern every pair-dependent multiplier or every actual output.
The general lower-degree argument and conditional fixed-source
implication are written proofs on the owning page, not consequences
of these finite tests. Author checks confer no independent standing.

`assets/README.md` describes the files in `assets/`.
