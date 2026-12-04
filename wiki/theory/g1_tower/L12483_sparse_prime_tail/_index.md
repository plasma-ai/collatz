---
name: theory/g1_tower/L12483_sparse_prime_tail
desc: "A complete prime slice pays its negative logarithmic tail by its reduced degree and leading coefficient."
tags: []
sources: []
id: L12483
statement: |
  Let P be a nonzero integer Laurent polynomial on a finite product
  of circles with normalized Haar measure. In one prime variable remove
  a monomial and replace z_p^g by
  a Haar variable zeta, where g is the gcd of the nonzero exponent
  differences (take g=1 for a single exponent). Write
  P=sum_(j=0)^D B_j zeta^j with B_D nonzero. Then
  integral log^-|P| <= D log(2)+integral log^-|B_D|. If P is a sum of
  complete native 3x+1 head dipoles, p>=5, and k heads carry the largest
  p exponent, the right side is at most D log(2)+log(2k). For k=1 it
  is at most D log(2)+c0, where c0=integral log^-|1-w|.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:45:37Z
---

# theory/g1_tower/L12483_sparse_prime_tail

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12483_sparse_prime_tail/_proof|_proof]]: Author-recorded proof of the stated claim, with its exact scope.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks
have no independent verification or Lean acceptance. The infinite
conclusion rests on the written argument, not on a finite sample.

This pays a full integrated small-value tail while retaining all lower
coefficient polynomials. It supplies no upper bound for the positive
root-escape contribution to Mahler measure.

**How to verify.** Read the [proof](_proof.md), then run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/main.py
```

[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/_index|The evidence page states the exact coverage and limitations]].

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/_index|The whole H1 sketch still lacks its cofinal source-dependent mass bound]].
