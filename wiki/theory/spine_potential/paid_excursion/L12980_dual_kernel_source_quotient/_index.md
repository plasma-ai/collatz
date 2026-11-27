---
name: theory/spine_potential/paid_excursion/L12980_dual_kernel_source_quotient
title: "L12980: Full source quotient from a two-dimensional kernel"
desc: "Full source quotient from a two-dimensional kernel."
tags: []
sources: []
id: L12980
statement: |
  Let A be an integer matrix of rank h with n=h+2 columns, X an integer
  source row nonzero on ker A, and z_j>0 rational weights. Choose any
  integer rational-kernel basis B and divide its two-row wedge coordinates
  by their common gcd to obtain primitive antisymmetric W_jk. Set
  T_j=sum_k W_jk X_k, g_j=gcd_k W_jk and nu=gcd_j T_j>0.
  Then the full original-source energy and weighted quotient are
  E=Dtilde/Ntilde=R/Q, where Dtilde=sum_(j<k)W_jk^2/(z_j z_k),
  Ntilde=sum_j T_j^2/z_j, Mtilde=sum_(j:T_j!=0)g_j^2/z_j,
  R=Dtilde/(nu^2 Mtilde), Q=Ntilde/(nu^2 Mtilde)>=1.
  For g_j>0 the restricted primitive source is T_j/g_j and is divisible
  by the full image nu; rank-deficient subsets with g_j=0 contribute zero.
status: proved
tier: 0
depends_on: [L12959]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T12:18:04Z
---

# L12980: Full source quotient from a two-dimensional kernel

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12980_dual_kernel_source_quotient/_proof|_proof]]: Author argument for the stated scope of L12980.

***

The [complete author argument](_proof.md) has tier 0 standing.
There is no independent review or formal verification.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_index|L12959 supplies the complete weighted source reserve, contents and quotient identities]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact local evidence]] reconstructs the finite witnesses
and mathematical inputs. It awards no independent tier or asymptotic conclusion.

## Roadmap

The stated finite or conditional result has a complete author argument.
[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/widening_payment|The complete payment argument]] explains its role, controls
and the remaining whole-target gap.
