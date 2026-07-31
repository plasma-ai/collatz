---
name: harness
desc: Preserved exact-arithmetic, structurally disjoint verification legs for the four wave-5 lots.
tags: []
sources: []
created: 2026-07-31T12:00:00Z
updated: 2026-07-31T09:47:52Z
---

# harness

[[_index|..]]

***

The four scripts read only a frozen tree extracted from commit
`078a0492eb6911dc3263b4f392ff34aa1f0e526e`. They use Python integers and
`fractions.Fraction`; no floating-point value decides a verdict. The aggregate
runner is:

```sh
.fractal/main.collatz.research.verify_wave5/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_wave5/memory/harness/run_all.py \
  --artifact-root .fractal/main.collatz.research.verify_wave5/tmp/artifact \
  --results-dir .fractal/main.collatz.research.verify_wave5/memory/harness/results
```

- `lot_a_disjoint.py` directly expands bit positions and accumulates a single
  exact Bernstein fraction; the author route composes affine block maps. Its
  false-boundary mutation exposes the decorative N5b predicate.
- `lot_b_disjoint.py` uses one modular exponentiation plus a digit recurrence
  for WELD, and reverse program generation plus greatest-bisimulation pair
  deletion for MINGAP; the author routes use coset-orbit enumeration and
  signature refinement.
- `lot_c_disjoint.py` generates global 3-smooth witnesses and distributes them
  backwards over exponent splits; the author census is offset-first.
- `lot_d_disjoint.py` finds shortest congruence-lattice vectors by a certified
  direct residue-box scan; the author uses Lagrange--Gauss reduction. It also
  proves that an absurd prediction mutation survives the thick-phase sentinel.

Every leg includes a false input that it rejects or a mutation that exposes an
artifact defect. Machine-readable rerun outputs live in `results/`.
