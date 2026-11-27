---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/evidence
desc: Exact complete polynomial contents, nonzero binary values, ternary row bounds and nonstationary reset controls.
tags: []
sources: []
created: 2026-10-30T01:53:59Z
updated: 2026-10-30T01:53:59Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/evidence

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/evidence/main.py|main.py]]: ...

***

This is author evidence for
[[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399's
restricted polynomial construction]] and the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/_index|nonstationary controls and open repairs]].
The all-h result rests on the mathematical proof. These checks are
finite and provide no independent verification tier.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/evidence/main.py
```

The complete run takes a few minutes, using Fraction and python-flint
from the repository environment. There is no reduced mode. The checker
fails on every mismatched obligation, including under Python -O. It
writes only disposable products under ignored `output/` and reads no
cached success output.

The exact finite witness file is `assets/finite_cases.json`. It records
the previously computed mathematical values, not a PASS transcript;
the entry point recomputes every row and compares it. The source words,
recurrences and finite domains are explicit in `util/`; no private file,
PDF, external service or random seed is needed. No file hash is used.

## Coverage

- Seven affine forms test anchor dependence of content away from2,3,
  including the factor59 at h=6 and factor11 at h=8.
- Twelve general-schedule cases compare a telescoped rational seed
  with the direct parity cylinder: four parameter tuples, each at
  two, three and five stages. Four swap patterns supply separate
  eight-stage cylinder checks.
- Ternary row operators are checked exactly for L=0,...,8 and
  2L<=n<=32, giving225 affine coefficient bounds.
- The complete base polynomials use j=2 and h=2,3,4,6,8,10,12,16.
  Their values and all coefficient contents are reconstructed. The
  exact binary moment formula and ternary lower bound are checked.
- Each of three fixed perturbation sequences, alternating,
  power-of-two and Thue--Morse, uses h=4,8,12,16 at j=2. An independent
  eight-stage parity-cylinder check tests its source residue.
- Functional identities are compared as exact bivariate coefficient
  dictionaries through degrees N-1 for N=2,4,8,16,32,64. Incorrect
  even or odd twists are rejected at N=16.
- Shifted power-of-two tests use (M,h)=(8,4),(16,8),(32,16) and
  j=M+1+offset with offset=0,h/2,h. Only the three offset-zero
  matrices lie wholly before the next reset; the other six are flagged
  as crossing it. Every case retains the entire original prefix.

Determinants have affine entries and degree at most h. Integer row
clearing, h+1 exact determinant evaluations, interpolation and an unused
evaluation reconstruct each polynomial. Its full coefficient gcd is
removed. The source residues use50000 bits in the first two polynomial
families and400000 bits in the shifted family. The series tail orders
justify the precision; any zero value at the working modulus refuses
an exact valuation. The fast modular residue used at400000 bits is
compared with the rational implementation at8192 bits.

Heights in the finite tables are coefficient l1 bit lengths, hence
conservative integer upper bounds on the binary logarithm. Reported
surplus is valuation minus that debit; dividing by h pays the polynomial
degree. Finite negative surplus is not an all-order obstruction.
