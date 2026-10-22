---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/scalar_shift_moments/evidence
desc: |
  Exact fixed-word checks of the complete scalar pencil, dyadic carry
  polynomials, a certified all-integer shift minimum, direct quadratic
  controls, and the full integer-relation moment image with attaining vectors.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T14:44:51Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/scalar_shift_moments/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/scalar_shift_moments/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/scalar_shift_moments/evidence/main.py|main.py]]: ...

***

The author checker [main.py](main.py) reconstructs all inputs from nine
literal exponent words: two negative integral cycles, six positive
rational controls including both inherited rank-loss witnesses, and
the repeated trivial word. It writes no files and takes a few seconds.
From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/scalar_shift_moments/evidence/main.py
```

The dependencies are the Python standard library, the shared
`tools.Checker` and `evidence_parser`, and the exact algebra helpers
in [the all-cut checker](../../all_cut_cancellation/evidence/main.py).
The imported helpers are `Algebra`, `require`, `valuation`,
`polynomial_gcd`, `divide`, and `kernel`, with the determinant and
polynomial trimming routines they call. They are reused author code,
not an independent derivation. All mandatory failures remain active
under optimized Python. There is no reduced quick mode.

The checker reconstructs every cut, every closing unit row and the
unreduced cofactor identity. It interpolates each complete norm pencil
and checks additional rational parameters by direct determinants.
It tests the exact coprime valuation formula and carry polynomial,
ordinary global integrality on the signed integral controls, and a
nonzero unit shift on both rank-loss controls. Constant states retain
their separate zero-image case.

For the word `(1,2,2)`, it proves an elementary two-sided tail bound
outside `[-20000,20000]` using the exact valuation ceiling 23, then
checks all 40001 integers in that interval. This certifies the minimum
over all integer shifts, not over all dyadic shifts or all words.
The `(3,1,1)` witness refutes the fixed-direction direct-moment bound
under the stated positive rational relaxation.

The integer-relation check constructs an exact Bezout basis for the
linear kernel, compares its quadratic image gcd with every two-row
minor, and supplies an integer vector attaining that gcd. It tests
the odd-period difference formula and exponent-gcd bound, including
the integral saturation at one, and the even-period exception. General
proofs and their use in the failed attack are on the
[mathematical page](../_index.md). These finite checks establish no
unrestricted cycle exclusion or independent verification tier.
