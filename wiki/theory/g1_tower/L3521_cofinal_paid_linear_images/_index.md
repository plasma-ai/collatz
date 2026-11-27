---
name: theory/g1_tower/L3521_cofinal_paid_linear_images
title: Cofinal paid prescribed linear images
desc: Primitive two-variable collisions and a controlled lift give cofinal positive full margins at adaptive precision, without integer-root separation.
tags: []
sources: []
id: L3521
statement: |
  Let p>=3 be odd, q=2/p, f=1+sum_(i>=1) f_i x^i have nonnegative integral coefficients and critical growth log2 max_(i<=L) max(1,f_i q^i)=o(L). Assume its coefficient gcd has stabilized at a positive odd h. Fix b>=1. There are unbounded L and nu with nu/L tending to 2 log2 p and integral degree-one sources P=A(x)z-[A(x)f(x)]_<=L, deg A<=L, A(0)=1, such that the nonzero image V=p^L P(q,z) has full content exactly h, odd slope, and V(f(q))=0 modulo 2^nu. A lift satisfies W_(L,b)(P)<=K p^L(b+F_L), where F_L=sum_(i<=L) f_i q^i and K is fixed. Its full primitive gain is at least h p^L/[K(b+F_L)] and tends to infinity. The construction has formal x-contact at least L+1; nu is evaluated contact. Neither absence of an integer bank root nor an H1-specific root-separation conclusion is asserted.
status: proved
tier: 0
depends_on: [L3515, L3516]
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T17:01:19Z
---

# Cofinal paid prescribed linear images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3521_cofinal_paid_linear_images/_proof|_proof]]: Primitive two-variable collisions and a controlled lift give cofinal positive full margins at adaptive precision, without integer-root separation.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent review or Lean verification is claimed.

**Dependency roles.** [[theory/g1_tower/L3515_exact_correction_images/_index|L3515 characterizes the correction-image module]]; [[theory/g1_tower/L3516_controlled_correction_lift/_index|L3516 pays the literal correction norm]].

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/paid_linear_images|whole-target construction]] explains the remaining H1 root-separation obligation. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|portable evidence]] checks finite witnesses and controls, not an infinite parameter census.

## How to verify

Read the proof and its stated hypotheses. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/main.py
```

## Roadmap

The stated result has no remaining proof gap at author-recorded standing. H1-specific integer-root escape remains open and is not part of this claim.
