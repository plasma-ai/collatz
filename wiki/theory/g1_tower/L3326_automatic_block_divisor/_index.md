---
name: theory/g1_tower/L3326_automatic_block_divisor
desc: |
  Carry-free Thue blocks force quadratic cyclotomic multiplicity in the complete determinant pencil.
tags: []
sources: []
id: L3326
statement: |
  Let tau(j) be binary digit-sum parity, w_0(Q,X)=X-1 and
  w_(j+1)=Q^(6+j+tau(j))w_j-2^(j+1). For positive integers n,m
  and a power of two L>=1 put Z_(n,L)=det(w_(a+Lb))_(0<=a,b<n),
  C=ceil(n/L), ell=m/gcd(m,L), and
  E=sum_(k>=1)max(0,n-4*C*ell*k). Then Phi_m(Q)^E divides
  Z_(n,L) in Z[Q,X]. In particular for n=L=2^r, r>=2,
  (Q^n-1)^(n(n-4)/8) divides Z_(n,n).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:20:00Z
updated: 2026-10-28T18:33:26Z
---

# theory/g1_tower/L3326_automatic_block_divisor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3326_automatic_block_divisor/_proof|_proof]]: A two-state block identity and weighted exterior products give an integral cyclotomic divisor.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains
the original boundary polynomial in every column and uses Taylor
vectors over a local power-series ring, rather than corank alone.

The result contradicts the proposed necessity of periodic depth tapes
for quadratic cyclotomic multiplicity. It is a polynomial divisibility
theorem, not an integer-orbit exclusion or a paid-height theorem.

**Verification.** Read the proof. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/evidence/_index|finite checks of the literal block identity and local root orders]]
also reconstruct full original-bank prices and counterexamples to
inheriting factors from isolated local toll differences. Run from the
repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/evidence/main.py
```

## Roadmap

The stated divisibility is complete. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/_index|automatic-block construction]]
still needs a cofinal original-bank height saving and nonzero-value
estimate. Arbitrary H1 need not have the carry-free identity. The
original L3002 lattice membership and repeated-factor escape are
separate open obligations.
