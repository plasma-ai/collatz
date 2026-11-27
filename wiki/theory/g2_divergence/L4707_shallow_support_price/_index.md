---
name: theory/g2_divergence/L4707_shallow_support_price
title: A shallow-history support price and its limited repair
desc: Complete depth-one histories force large short-support prices; logarithmic support gives a cheap lift whose primitive quality tends to zero.
tags: []
sources: []
id: L4707
statement: >-
  Let k>=3 be odd, R=2^k and n=(2R-1)/3. Let x_t be the positive
  ternary shortcut orbit of n and z_t=x_t+1. Its time zero is globally
  present-dominated of depth one. For 2<=S<=k and integer q_0,...,q_S
  with q_S odd and sum_j q_j*z_j=sum_j q_j*z_(j+1)=0, define
  H=sum_j 2^(S-j)*abs(q_j). Then v2(q_0)=k-S and
  H>=R+2*z_0*2^(k-S). At S=k there is such a vector with q_0=1 and
  H=(22R+19)/3. For the full original-source image selected at row two,
  its raw coordinates are A=-14R-17 and B=-(34R^2+36R+17)/3;
  its full gcd g divides 4590, its primitive evaluation at n has exact
  binary precision k+3, and its primitive quality
  2^(k+3)*g/(abs(A)+abs(B)) is at most 3240/R and tends to zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:11:09Z
updated: 2026-10-27T17:19:46Z
---

# A shallow-history support price and its limited repair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4707_shallow_support_price/_proof|_proof]]: Two exact row identities force the first coefficient; three columns repair the price without repairing image quality.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
The [proof](_proof.md) treats one explicit infinite family of convergent
positive histories. It refutes a pointwise depth-only short-support price
bound and the inference that bounded normalized coefficient price alone
supplies image quality. It does not refute L528 or a divergence-dependent
cofinal estimate.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/paid_support|paid-support construction]]
states the general signed and quinary controls, quotient-price interface,
and even-content circuits. The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|evidence entry point]]
checks 347 complete histories across those three maps, including the exact
lower bound, explicit preimage, original image and full content.

## Roadmap

The stated family, obstruction and repair are proved at author standing.
A joint cofinal price and primitive-image estimate remains open.
