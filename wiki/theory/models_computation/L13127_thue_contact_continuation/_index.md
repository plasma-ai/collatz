---
name: theory/models_computation/L13127_thue_contact_continuation
title: "Thue contact degrees, short formal pencils and complete continuation"
desc: "A six-index ternary Newton bound controls both contact-generator degrees and gives short independent formal pairs; specialization and integer lifting prices remain separate."
tags: []
sources: []
id: L13127
statement: |
  Put epsilon_l=popcount(l) mod 2, E_l=sum_(i=0..l)epsilon_i,
  C(l)=l(l-1)/2, M_l=(7*2^(28+5l)-51*3^(15+3l))/5,
  h_l=2^(38l+E_l)M_l/3^(30l+E_l+15), and
  G(Q)=sum_(l>=0)h_l Q^C(l), retaining both deposits at exponent zero.
  Write L_d=max{l>=1:C(l)<=d}. For every positive real weight, the
  extreme minimizing support indices of v3(G_n)+weight*n differ by
  at most six. Every nonzero rational polynomial pair (A,B) with
  degrees at most d and AG-B=0 mod Q^R, R>d, satisfies
  R<=2d+6L_d+15. The order-R rational contact module has a reduced
  polynomial basis with degrees delta_1<=delta_2, sum R, and
  delta_2<=R/2+3L_floor(R/2)+15/2=R/2+O(sqrt(R)).
  Let P_(D,R) be its complete integral degree-at-most-D lattice.
  Whenever D>=R/2+3L_floor(R/2)+15/2,
  Sat(sum_(j=0..2)Q^j P_(D,R))=P_(D+2,R), with saturation in
  the full ambient integer coefficient space. The kernel of the
  next three coefficient equations on this saturation is exactly
  P_(D+2,R+3). The condition holds for R=floor(3D/2), D>=384.
  For every fixed 1/2<a<1 and all sufficiently large R there are
  two Q[Q]-independent integral contacts of degrees at most
  d=ceil(R/2+R^a), with coefficient log height
  O(R^(3/2-a)+R^(1-a)log(R)). Their determinant is Q^R S(Q),
  where S is a nonzero integer polynomial of degree at most 2d-R
  and log height o(R). No nonvanishing of S(2^10/3^8), uniform
  saturation index, useful real cone, or original-source height is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T11:38:00Z
updated: 2026-10-30T11:44:23Z
---

# Thue contact degrees, short formal pencils and complete continuation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13127_thue_contact_continuation/_proof|_proof]]: Bounded gaps between maximum Thue discrepancies control Newton edges; row reduction and finite-grid counting give the formal consequences.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
includes the infinite Newton-edge argument, polynomial row reduction,
saturation identity and elementary counting construction. It uses no
unreconstructed external theorem. Finite evidence does not establish its
universal quantifiers.

**Application and limit.** The
[[research/models_computation/source_arithmetic_tools/mahler/contact_continuation|complete continuation and specialized-pencil tests]]
apply the result to the
[[research/models_computation/source_arithmetic_tools/mahler/cone_lifting|whole odd-constant lifting price]].
Formal independence need not survive specialization. The fixed-positive
exact-denominator control on that page shares the Newton profile and
coefficient-height order, so it also has short formal pencils. This prevents
using the theorem alone as a positive-original exclusion.

**How to verify.** Read the proof for the universal result. The following
finite check reconstructs the first 512 support valuations, complete lattice
updates, original prices and selected specialized pencils:

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part contact_continuation
```

## Roadmap

The formal degree, short-pencil and saturated-continuation conclusions are
complete at author standing. Uniform integer lifting, actual-source
specialization escape and all unchanged-original native transfers remain open.
