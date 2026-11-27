---
name: theory/g2_divergence/L4708_anchored_precision_price
title: Anchored binary precision with its asymptotic coefficient price
desc: A fixed rational bank has exact odd-content classes and an anchored price norm; compatible growing valuations admit integer lifts with bounded rounding error.
tags: []
sources: []
id: L4708
statement: >-
  Fix a nonzero integer n, an odd positive integer p, an integer L>=0, a rational
  matrix R with N columns, a two-row integer matrix Phi whose first row
  is divisible by p, and positive rational weights rho_j. Put
  E(q)=(n*(Phi*q)_0+(Phi*q)_1)/2^L and H(q)=sum rho_j*abs(q_j).
  Suppose the integer affine set Rq=0, q_0=1, E(q)=p*y is nonempty,
  its y coordinates are e+d*Z with d>0 and 2^v2(d) dividing e, and
  Phi has rank two on the real space Rq=0,q_0=0. For each integer r>=v2(d) let
  u_r be the least positive odd solution of 2^r*u_r=e modulo d and
  y_r=2^r*u_r. Let h>0 generate the first image coordinates of the
  integer kernel Rq=0,q_0=0,E(q)=0, and let alpha_r be the first
  image coordinate divided by p of any anchored lift at y_r. Define
  g_r=max{g:g divides u_r and gcd(h/p,g) divides alpha_r} and D_r=u_r/g_r.
  There are anchored integer lifts at y_r whose second image coordinate
  divided by p is bounded and nonzero, whose full-gcd-normalized binary
  precision tends to infinity, and whose primitive quality differs from
  abs(n)/D_r by a quantity tending to zero. Their price is
  y_r*kappa+O(1), where kappa is the minimum of H(q) over real q
  satisfying Rq=0,q_0=0,Phi*q=(p*2^L/n,0). For these prescribed images
  the least anchored integer price also equals y_r*kappa+O(1).
  All constants depend on the fixed bank; no uniformity over banks is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:49:58Z
---

# Anchored binary precision with its asymptotic coefficient price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4708_anchored_precision_price/_proof|_proof]]: Selected values form an arithmetic progression; one source-zero image direction controls odd content, and rational norm minimizers admit bounded integer corrections.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
The [proof](_proof.md) uses rational affine lattices, full content removal,
and bounded rounding in an integer kernel. No independent review is claimed.
The primitive quality is 2^M/(|A|+|B|), where (A,B) is the primitive
image and M=v2(A*n+B).

The theorem concerns one fixed bank. It gives neither an H2-dependent
price ceiling nor unbounded quality along changing banks. In particular,
signed cycles and finite quinary controls satisfy its hypotheses.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/selected_values|selected-value analysis]]
states the actual-orbit specialization, necessary support length, exact
counterexamples and remaining cofinal gap. Its
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|executable evidence]]
reconstructs 48 matching rational norm certificates and the integer lifts.

## Roadmap

The fixed-bank statement is proved at author standing. Uniform control
of primitive direction and price on actual divergent H2 supports is open.
