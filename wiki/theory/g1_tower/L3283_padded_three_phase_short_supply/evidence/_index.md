---
name: theory/g1_tower/L3283_padded_three_phase_short_supply/evidence
desc: |
  Exact homogeneous bases and condensation identities, with certified
  finite padded-lattice transformations and all-order jet checks.
tags: []
sources: []
created: 2026-10-26T13:10:00Z
updated: 2026-10-26T14:44:52Z
---

# theory/g1_tower/L3283_padded_three_phase_short_supply/evidence

[[theory/g1_tower/L3283_padded_three_phase_short_supply/_index|..]]

[[theory/g1_tower/L3283_padded_three_phase_short_supply/evidence/main.py|main.py]]: Exact finite arithmetic supporting the cofinal proof.

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3283_padded_three_phase_short_supply/evidence/main.py
```

The twelve required finite bases are normalized rational Hankel
determinants of orders eight and nine, shifts zero through two, and
multipliers three and five. The script computes them directly. It
also checks the normalized condensation identity and its strict
valuation separation at further orders, the exact mixed-difference
formula used for the bulk minor, and the rational integral giving the
volume-saving coefficient.

Finite padded lattices are reconstructed from the actual primitive
pencils. Hermite and lattice-reduction transformations are checked by
exact matrix multiplication and unimodularity. The resulting full rank,
power-of-two index, two short independent rows, and every Hasse bound
on those rows are checked directly at the compatible modular seed.
Both multipliers and both signs occur. Full mode additionally includes
order fourteen; quick mode retains all twelve required bases and the
order-seven lattice controls.

Since the basis determinant is a power of two, its reduction modulo
three is invertible. Solve for the constant coefficient vector modulo
three, lift the solution coefficients to {-1,0,1}, and form that
integer combination of reduced rows. The script checks its constant
residue, its same-bank value divisibility, and the finite norm-log
bounds 270 at order seven and 1652 at order fourteen. This retains
the inputs and witnesses needed for the research page's short-coset
test. It supplies no cofinal coset-height theorem.

The cofinal statements use the proof's induction and strict-minor
argument. The finite padded lattices are interface tests, not evidence
for an extrapolated asymptotic. All inputs are explicit in the script;
there are no cached or private witnesses. Dependencies are the repository
environment, python-flint and the standard library. Full mode normally
takes a few minutes. Checks use the repository Checker and remain active
under `python -O`.
