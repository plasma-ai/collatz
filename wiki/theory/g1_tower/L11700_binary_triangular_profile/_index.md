---
name: theory/g1_tower/L11700_binary_triangular_profile
desc: |
  Exact binary triangular exponents give a carry-independent covering bound
  for the nonlinear coefficient lattice, before any ternary coset is imposed.
tags: []
sources: []
id: L11700
statement: |
  For r>=1 put m=3r, n=2r, c_i=i(i-1)/2+sum_(k=0)^i floor(sqrt(k)),
  Delta_l=c_(l+1)-c_l, E=m(m+1)/2+mn+18(m+n+1),
  h_j=j(m+n-j), and w_j=2^((m+18)j)/3^(h_j+17j).
  Let f_i=eta_i*2^c_i for arbitrary rational eta_i with v2(eta_i)=0.
  Let Lambda_0 be the lattice of a in Z^(n+1) with a_0=0 and
  v2(sum_(j=0)^n 2^(mj)*a_j*f_(k-j)/3^h_j)+18k>=E for every k>m.
  Define beta_j=max(0,E-18(m+n-j+1)-mj-(n-j)Delta_(m-j)-c_(m-j+1)).
  Lambda_0 has an upper triangular integer basis supported on coordinates
  j,...,n with diagonal 2^beta_j, for j=1,...,n; these are its exact upper
  Hermite diagonal entries. Put R=2^beta_n*w_n.
  Then max_j(2^beta_j*w_j)<=max(1,R). The binary head-one coset is nonempty
  and contains a vector of W=sum_j w_j*abs(a_j) at most
  1+(n/2)*max(1,R). Every nonzero vector of Lambda_0 has
  log2 W>=-(m+n+1)*sqrt(m+1).
  These statements impose no ternary contact condition and assert no native
  source-height estimate for arbitrary carries.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:13:22Z
---

# theory/g1_tower/L11700_binary_triangular_profile

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11700_binary_triangular_profile/_proof|_proof]]: Unique binary minor valuations determine the full lattice flag and both norm bounds.

[[theory/g1_tower/L11700_binary_triangular_profile/evidence/_index|evidence/]]: Exact HNF and inverse-minor checks for the nonlinear binary lattice and rational unit variants.

***

The [proof](_proof.md) is author-recorded, tier 0. It identifies the
whole binary lattice through unique least-valuation minors and a paid
integer triangular basis. The weighted upper bound is uniform in the
binary units, including odd carry cofactors at the stated valuation profile.

This closes the binary covering part of the
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|guarded source-coset construction]].
It does not control the extra ternary condition or prove
[[theory/g1_tower/L11699_eventual_coset_price/_index|its eventual coupled price]].
The proof of the stated lattice theorem is self-contained; these are
application links, not additional premises.

The [exact evidence](evidence/main.py) rebuilds the lattice at eight
orders with three different rational unit sequences, checks its full HNF
diagonal, and checks the covering-cost comparison by integer arithmetic.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L11700_binary_triangular_profile/evidence/main.py
```

The finite checks do not replace the proof or constitute independent review.

## Roadmap

The binary statement is proved at author standing. Ternary phase selection
and arbitrary actual-H1 coverage remain open in the
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/_index|complete fixed-source argument]].
