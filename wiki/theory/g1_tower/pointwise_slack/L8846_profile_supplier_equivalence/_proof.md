---
name: theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_proof
desc: |
  Complete author-recorded argument for L8846.
tags: []
sources: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:47:00Z
---

# theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_proof

***

## Fixed-depth finiteness

Write a=log2(3), theta=a-1, rho=.049 and delta=.01. Positivity gives
xi_j=2^B_j m_j/3^E_j>=M, where E_j=sum_(i<j)D_i. Combining this with
the envelope yields E_j<=B_j+c/a. The assumed inequality at depth r,
the toll ceilings and log X<=aN+log M+c imply

```text
(rho-delta*a)N <= (1+delta)log M+delta*c+c_r.       (FD)
```

Its coefficient is positive. Thus at fixed r,M,c, N is bounded;
the envelope window bounds E_r. There are finitely many integer clock
tuples and toll tuples under these bounds, and their banks are determined
by the fixed M. Every depth is finite. This argument uses a different
c_r at every depth, with no uniform estimate as r grows.

The displayed premise is the precise finite-dimensional arithmetic
interface needed here. The positive-sum application of the published
Evertse theorem is one proposed source of that interface; this claim is
conditional on the interface itself and does not reexamine or promote a
source proof. In particular no uniform-dimensional conclusion is imported.

## Tree equivalence

The tree consists of all finite admissible paths with the same M,c,phi,
ordered by extension. It is closed under taking prefixes. By FD it is
finitely branching. An infinite such tree has an infinite branch by
König's lemma. Along that branch K_i>=phi(i) tends to infinity, contrary
to G_h. Hence G_h makes each tree finite. Conversely any infinite
counterpath has the nondecreasing lower profile
phi(i)=min_(l>=i)K_l, which tends to infinity and is at least h. Its
prefixes give an infinite tree.

On a finite tree, the maximum of Lambda-delta log X is finite. Taking
this maximum, or zero if larger, gives B_(M,c,phi) and A_h=0.
This direction is a compactness consequence, not an effective construction
of the constant.

## Supplier consumer

For any n-edge prefix, concavity and the envelope window give

```text
H_D <= n[1+log((2N+c/a)/n)].
```

If K_i tends to infinity then N/n tends to infinity, so H_D=o(N).
The same path's floor and envelope imply

```text
Lambda-delta log X
  >= (rho-delta*a)N-(1+delta)log M-delta*c.
```

The supplier's right side is A_h H_D+B_(M,c,phi)=o(N), a contradiction.
This direction needs no fixed-depth premise. All constants pertain to
one fixed source, envelope and lower profile.

If one additionally fixes an upper clock profile psi(i), finite branching
is elementary: K has finitely many choices at each node, the envelope
window bounds D, and the ceiling bounds C. The analogous equivalence
with B_(M,c,phi,psi) needs no FD. Removing psi is exactly where FD is used.

## Cycle scope and integrality

No single repeated cycle obeys an unbounded lower clock profile.
Nevertheless G_h has a fixed-bank cycle-ladder consequence, proved in
[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|L8851]].
The equivalence here does not remove that consequence. The unprofiled
[[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|L8833]],
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|L8843]]
and [[theory/g1_tower/pointwise_slack/L8845_block_arithmetic_conversion/_index|L8845]]
have separate repetition consequences described in
[[research/spine_potential/pointwise_slack/profiles|the supplier scope analysis]].

Ordinary integrality is used in finiteness of the choices at fixed depth;
one fixed M and one c are used at every level. Changing finite CRT sources
does not produce a branch of this tree. This is an equivalence to G_h,
not a strictly weaker keystone.
