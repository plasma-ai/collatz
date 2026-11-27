---
name: theory/g1_tower/L11701_scalar_ternary_absorption_obstruction/_proof
desc: |
  A subquadratic lower norm bound exceeds the negative quadratic scalar threshold.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11701_scalar_ternary_absorption_obstruction/_proof

***

Put alpha=log2 3. The exact binary basis in
[[theory/g1_tower/L11700_binary_triangular_profile/_index|L11700]] gives,
for every nonzero v in the head-zero lattice,

    log2 W(v)>=-(5r+1)sqrt(3r+1)=-O(r^(3/2)).           (1)

Let B_i=sum_(k<=i)floor(sqrt k) and H_j=j(m+n-j)+c_(m-j)+17m.
For x=n-j,

    H_n-H_(n-x)=x(x+1)/2+B_r-B_(r+x).                  (2)

The bound B_(r+x)-B_r<=x sqrt(r+x)<=x sqrt(3r) shows
H-H_n=O(r), by maximizing x sqrt(3r)-x(x+1)/2 over x>=0.
Since H_n=mn+c_r+17m, the exact modulus from
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|L11697]] obeys

    G=c_r+17r+16+O(r)=r^2/2+O(r^(3/2)).                (3)

The last binary exponent is eventually positive, and its definition gives

    log2 R=(10-6alpha)r^2+O(r^(3/2)).                  (4)

Consequently

    log2(R/3^G)=(10-13alpha/2)r^2+O(r^(3/2)).         (5)

The quadratic coefficient is negative: 3^13=1594323>1048576=2^20.
Thus (1) is strictly larger than (5) for every sufficiently large r.
No nonzero vector meets the stated scalar threshold.

A unit value of ell(v) modulo 3 permits correcting every ternary residue
by a multiplier with magnitude below 3^G. The inequality W(v)<=R/3^G
would pay that uniform multiplier bound, but it is only a sufficient
criterion. Its failure does not require a large multiplier for the
particular target residue, and does not constrain the price of several
directions used together. No source exclusion follows from this obstruction.
