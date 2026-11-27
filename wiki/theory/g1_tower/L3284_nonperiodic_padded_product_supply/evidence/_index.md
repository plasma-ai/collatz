---
name: theory/g1_tower/L3284_nonperiodic_padded_product_supply/evidence
desc: |
  Exact affine cocycles, Taylor minors and padded-lattice transformations
  retain the seed-seven bank and multiplier/sign cyclic controls.
tags: []
sources: []
created: 2026-10-26T14:30:00Z
updated: 2026-10-26T14:30:00Z
---

# theory/g1_tower/L3284_nonperiodic_padded_product_supply/evidence

[[theory/g1_tower/L3284_nonperiodic_padded_product_supply/_index|..]]

[[theory/g1_tower/L3284_nonperiodic_padded_product_supply/evidence/main.py|main.py]]: Exact finite interfaces of the nonperiodic short-supply proof.

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3284_nonperiodic_padded_product_supply/evidence/main.py
```

The script reconstructs exact shortcut cocycles and spaced odd-state
samples for three controls: the original seed-seven exit `x_0=27M-1`
at M=1 for 3x+1, the positive fixed point M=1 for 3x-1, and the
positive M=1 cycle for 5x+1. It never discards their integer roots.

At n=64,m=6 it forms the actual six product polynomials, evaluates
their Hasse derivatives from coefficients, and checks the exact Taylor
valuation matrix, strict assignment, and determinant valuation. The
constants in the short-supply bound and finite instances of the binomial
valuation inequality are also checked. These are arithmetic interface
tests; the proof supplies the infinite clock and lattice conclusions.
An additional degree-16 fixture uses the explicit irregular clocks
`1024+20j+floor(j^2/7)+binary_digit_sum(j)`, odd slopes
`3^(j^2+3j+1)`, and affine values `(2j+1)2^T_j` at the one bank 7.
It tests the algebra without a periodic clock or a claimed orbit realizer.

At n=12,m=3 it additionally constructs the complete padded lattice.
Hermite and lattice-reduction transformations are certified by exact
matrix multiplication and unimodularity. The power-of-two index and
the predicted minor bound are checked. Two returned short rows are
independent and both retain a double root at their actual bank. This
is a negative control for root escape, not a failed valuation estimate.

The same smaller construction is tested on two formal tapes, with gaps
one and depths `1+ceil(j/3)` or `1+j+t_j`, where t_j is the parity
of the binary digit sum of j. Their compatible banks are reconstructed
modulo a power of two strictly exceeding every required valuation.
These finite residues are not declared to be infinite integer realizers.
The tests check one-bank divisibility and the actual padded
transformations on noncyclic data.

Quick mode retains all three smaller lattice controls and the full
degree-64 test for the seed-seven bank; full mode includes degree 64
for all three controls. All inputs are in the script and reconstructed
on each run; there is no cached or private witness. Dependencies are
the repository environment, python-flint and the standard library.
The repository Checker remains active under `python -O`.
