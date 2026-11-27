---
name: theory/g1_tower/L1455_growing_carry_image_index/evidence
desc: |
  Exact growing-image indices, cyclic controls, cone obstruction and
  coefficient-cost identities for L1455 and L1456. No asymptotic fit is used.
tags: []
sources: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:13:46Z
---

# theory/g1_tower/L1455_growing_carry_image_index/evidence

[[theory/g1_tower/L1455_growing_carry_image_index/_index|..]]

[[theory/g1_tower/L1455_growing_carry_image_index/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L1455_growing_carry_image_index/evidence/main.py
```

All inputs are explicit in `main.py`. It reconstructs affine rows by exact
integer recurrences, computes their integer row lattice by projection and
vertical gcd, and independently compares the determinant against the gcd of
all two-row minors when there are at most sixteen rows. Rational comparisons
decide every certificate check. Floating-point logarithms describe diagnostic
ratios only and decide no check. The common harness remains active under `-O`.
No cached output or external reduction package is used.

The declared ranges are:

- Exact ramp indices for `(q,c)=(3,1),(3,-1),(5,1)`, starting depth in
  `{1,4,11}`, increment in `{1,2,3}`, gap in `{1,2,4}`, and final row index
  in `{2,3,4,8,16,24}`.
- Index divisibility on a linear ramp, bounded irregular increments, a
  shallow-burst family, and twenty-four finite tapes generated from the fixed
  pseudorandom seed 1452, with depths from 1 through 17 and gaps from 1
  through 7. The arbitrary tapes test the algebra; they are not H1 witnesses.
- Rank-one cycles with bank 1 for all three maps, and actual rank-two orbits
  through seeds 7, 17 and 17 respectively, with final row indices through 64.
  The latter retain their fixed banks and every computed pair bound is checked
  against that bank. The seed-7 initial basis is checked explicitly.
- The index-nine cone obstruction at rational seed 1/3, for binary precision
  2 through 10, with all tested positive first coordinates below twice the
  modulus. The universal statement is the written proof, not this range.
- Exact carry ratios, primitive endpoints, merged carries coprime to 6, and
  geometric upper bounds on proportional ramp windows `i=k` in
  `{4,8,16,32,64,128}`. These calibrate
  [[theory/g1_tower/L1456_carry_elimination_height_cost/_index|L1456's analytic
  coefficient-height lower bounds]].

The infinite index theorem and asymptotic height costs rest on the proofs.
These finite checks provide author evidence and no independent verification
tier. In particular, growing finite pair bounds do not prove the missing
all-H1 supplier.
