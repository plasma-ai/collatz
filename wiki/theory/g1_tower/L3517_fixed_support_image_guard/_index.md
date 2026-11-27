---
name: theory/g1_tower/L3517_fixed_support_image_guard
title: Fixed-support image guard with paid literal cost
desc: A small evaluated correction controls signs independently of the literal lift and permits a fixed support threshold.
tags: []
sources: []
id: L3517
statement: |
  Let p>=3 be odd, q=2/p, and f=1+sum_(i>=1) f_i x^i have nonnegative integer coefficients, critical growth log2 max_(i<=L) max(1,f_i q^i)=o(L), and stabilized positive odd coefficient gcd h. Fix integers D,J>=1 and b>=1. Put F_L=sum_(i<=L) f_i q^i, B_L=p^L F_L, V0=p^L z-B_L, and W_b(E)=sum |E_k|b^k. Suppose at unbounded L there are nu>=L+1, liminf nu/L>log2 p, and degree-at-most-D integer E such that E(f(q))=-V0(f(q))/2^J modulo 2^(nu-J), E(1)=0 modulo h, and 2^J W_b(E)<p^L(1+F_L). Then V=V0+2^J E is the image p^L P(q,z) of an integral source P=sum A_k z^k-[sum A_k f^k]_<=L, with deg A_k<=L, A_1(0)=1 and A_k(0)=0 for k>1. A lift has full literal norm W_(L,b)(P)=p^L 2^o(L), V(-Z)<0 for every real 1<=Z<=b, and 2^nu oddpart(content(V))/W_(L,b)(P) tends to infinity. The required E for arbitrary H1 is not asserted.
status: proved
tier: 0
depends_on: [L3498, L3515, L3516]
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T17:01:19Z
---

# Fixed-support image guard with paid literal cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3517_fixed_support_image_guard/_proof|_proof]]: A small evaluated correction controls signs independently of the literal lift and permits a fixed support threshold.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent review or Lean verification is claimed.

**Dependency roles.** [[theory/g1_tower/L3498_graded_source_ceiling/_index|L3498 supplies the ordinary integer ceiling]]; [[theory/g1_tower/L3515_exact_correction_images/_index|L3515 characterizes the correction-image module]]; [[theory/g1_tower/L3516_controlled_correction_lift/_index|L3516 pays the literal correction norm]].

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/paid_linear_images|whole-target construction]] explains the remaining H1 root-separation obligation. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|portable evidence]] checks finite witnesses and controls, not an infinite parameter census.

## How to verify

Read the proof and its stated hypotheses. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/main.py
```

## Roadmap

The stated result has no remaining proof gap at author-recorded standing. H1-specific integer-root escape remains open and is not part of this claim.
