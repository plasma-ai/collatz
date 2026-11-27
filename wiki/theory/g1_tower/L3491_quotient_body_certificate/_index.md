---
name: theory/g1_tower/L3491_quotient_body_certificate
title: A full coefficient body gives a root-free finite certificate
desc: |
  An exact rational quotient body, all-integer-root barrier and finite normalization give a sufficient original-bank certificate.
tags: []
sources: []
id: L3491
statement: |
  Let f be a formal series with nonnegative integer coefficients. Fix M>=L>=1 and the complete
  rational kernel K of A1 f+(3q-2)C f^2-B=O(q^(M+1)), deg A1,deg B<=L, deg C<L.
  Put E=3^L(A1(2/3),B(2/3)), W=D_L(A1)+D_L(C), and suppose rank E=2.
  Then the image B_K of W<=1 is a compact rational centrally symmetric polygon
  with interior, and every rational pair has an attained rational minimum W lift.
  Let Lambda be the odd saturation of E(K intersect Z^(2L+1)), divided by its
  common dyadic coordinate factor; let alpha in Z_2, kappa>=0 integer,
  D=det Lambda, A=area B_K, and suppose
  v2(a alpha+b)>=kappa on Lambda. Set H=2 sqrt(D/A) and
  R=min{gamma_K(a,-an):(a,-an) in Lambda, a!=0, n>=1 integer}.
  If R>H, an integer-root-free vector of Lambda has gamma_K<=H and a cleared
  integral coefficient lift with fully primitive certified W-gain at least 2^kappa/H.
  This uses a finite certified order, or the convention v2(0)=infinity;
  under a positive integer realizer root-freeness gives nonzero value.
  For one positive 3x+1 integer orbit, alpha=N=x0+1 and F_L=sum_(n<=L)f_n(2/3)^n,
  this gain divided by (1+F_L)^2 is at most 4N^2. Hence unbounded
  2^kappa/(H(1+F_L)^2) along such actual kernels excludes that one integer realizer.
status: proved
tier: 0
depends_on: [L3489]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:25:50Z
---

# A full coefficient body gives a root-free finite certificate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3491_quotient_body_certificate/_proof|_proof]]: Complete author-recorded argument with explicit hypotheses and scope.

***

The [proof](_proof.md) establishes the stated standing at author-recorded tier 0. No independent review or Lean proof is claimed.

**Dependency roles.** [[theory/g1_tower/L3489_quadratic_linear_image_map/_index|L3489]] supplies the finite original-integer height bound.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/_index|coefficient-body argument]] explains its role in the L527 sketch. Its [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence/_index|portable evidence]] reconstructs the stated finite witnesses and controls. It does not prove a cofinal H1 estimate.

**Verification record.** The mathematical argument and the finite checks are author-recorded. The checker uses exact integer and rational arithmetic; this is not independent verification.

## Roadmap

The stated finite or conditional result is proved at the recorded standing. The remaining arbitrary-H1 selection and cumulative height estimate are identified in the linked research argument.
