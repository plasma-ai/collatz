---
name: theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/README
title: L587 independent verification harness
desc: Rerun instructions for the three independent L587 verifier legs -- transport.py, mag2_direct.py, and uniform_and_surface.py, verifier-written, stdlib-only, exact arithmetic, importing none of the candidate's evidence code; each leg pairs with a planted negative control that must print VERDICT=FAIL and exit nonzero.
tags: []
sources: []
created: 2026-07-30T09:47:37Z
updated: 2026-09-05T00:54:50Z
---

# L587 independent verification harness

***

These programs are verifier-written, standard-library-only, exact-arithmetic
legs. They do not import or execute the candidate's evidence code.

Run from the repository root:

```sh
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/transport.py
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/mag2_direct.py
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/uniform_and_surface.py
```

Each leg has a planted negative control. The normal command must print
`VERDICT=PASS` and exit zero; the corresponding control must print
`VERDICT=FAIL` and exit nonzero:

```sh
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/transport.py --control
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/mag2_direct.py --control
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/uniform_and_surface.py --control
```

The legs use three deliberately different primitives:

- `transport.py` evaluates the seam and rotation identities as exact rational
  identities before reducing rational numbers modulo an odd conductor.
- `mag2_direct.py` generates the relevant Christoffel necklaces from floor
  differences and computes each Laurent numerator by clearing its power-of-two
  denominator. This is the structurally disjoint reproduction of the candidate's
  magnitude-2 census: it uses neither the standard-word recursion, the Wronskian
  collapse, nor modular inverse accumulation.
- `uniform_and_surface.py` checks the two-monomial certificates and all direct
  collapsed residues over every integer magnitude in the claimed ranges at
  levels 5, 7, and 8. It also exhibits exact counterexamples to two sentences of
  the frozen dossier and to its large-magnitude decimal inequality.

The controls alter mathematical input, not merely an expected output string: the
transport control deletes the required wrap multiplier, while each census
control replaces one odd conductor by the loophole conductor (1). Thus each leg
goes red in a world where the identity or exclusion it checks is false.
