---
name: theory/g0_cycles/L2909_finite_adic_profile_obstruction
desc: "No fixed finite residue system, including binary and ternary digits, combined with continuous normalized-height profiles strictly ranks all literal dyadic-hole returns."
tags: []
sources: []
id: L2909
statement: |
  For b=2^H let J_H consist of the integers h with b<=h<2b,
  h=3 modulo 4 and 3h+1>=4b. A P return is the literal ordinary
  odd Collatz path with exponents (1,2), from h in J_H to w in J_H,
  with its intermediate odd value in [2b,4b). A Q return has
  exponents (1,1,3), with both intermediate odd values in [2b,4b).
  For every positive integer M there is no family of continuous
  functions f_r:[4/3,2]->R, indexed by r in Z/MZ, such that
  f_(w mod M)(w/b)<f_(h mod M)(h/b) on every P and Q return
  at every H, even when both endpoints are required to be prime
  to three. The same family of functions is used at every H.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2909_finite_adic_profile_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2909_finite_adic_profile_obstruction/_proof|_proof]]: A finite future fixes the binary residue, a finite past fixes the ternary residue, and the remaining residue coordinates form a permutation extension of an irrational rotation.

[[theory/g0_cycles/L2909_finite_adic_profile_obstruction/evidence/_index|evidence/]]: Exact finite codes, their covariance, CRT lifts to literal ordinary returns, and the named signed and multiplier controls.

***

**Standing.** The proof is author-recorded, elementary and source-free.
The finite evidence tests the coding and lifting interfaces; it does not
replace the uniform proof and confers no independent tier.

This closes the fixed combined real/residue repair left outside
[[theory/g0_cycles/L2907_dyadic_hole_residue_barrier/_index|L2907]].
In particular the modulus may contain arbitrary fixed powers of two
and three. A binary code must retain future letters, and a ternary code
must retain past letters; treating either as a permutation coordinate
would be incorrect.

The statement concerns one family of profiles across all levels and
strict decrease on every stated edge. It does not exclude profiles that
change with H, precision that grows with H, path-dependent ranks, or
arguments about a complete closed set of ordinary integer states.
It proves no cycle exclusion and does not classify the strength of a
remaining whole-cycle supplier.

Run the exact checker from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2909_finite_adic_profile_obstruction/evidence/main.py
```

## Roadmap

The stated fixed finite-adic and continuous-profile obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Developing $H$-dependent profiles, growing-precision ranks, or whole-cycle integer-state arguments remains open outside this card.
