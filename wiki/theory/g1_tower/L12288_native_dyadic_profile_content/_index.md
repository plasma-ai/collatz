---
name: theory/g1_tower/L12288_native_dyadic_profile_content
title: The full dyadic coefficient profile in a native original value
desc: Valuations of the complete powers of F give a finite certifiable value divisor and an affine-profile gain proportional to n, without replacing the original polynomial or its source.
tags: []
sources: []
id: L12288
statement: |
  Let F be an integer formal series, F(2/3)=-C in Q_2 with C an
  integer, n>=3 and N=2n-2. For integral Q_0,...,Q_4 with
  deg Q_0<=n-1, deg Q_j<=n-2 for j>=1 and sum Q_j F^j=O(z^N),
  put J(X)=3^(n-1) sum Q_j(2/3)(-X)^j. Define
  mu_n=inf over 1<=j<=4 and l>=n of
  max(N,l)+v_2([z^l]F^j), with v_2(0)=infinity.
  Then 2^mu_n divides J(C); if mu_n=infinity, J(C)=0.
  The finite value of mu_n is certified by the coefficients through
  degree mu_n. If gamma,b>=0 and every nonzero coefficient c_l
  of F satisfies v_2(c_l)>=gamma*l-b, then
  v_2(J(C))>=N+ceil(gamma*n-4b), in addition to the basic bound N.
  If F has nonnegative coefficients, C>=1 and
  S_(n-1)=sum_(l<n)c_l(2/3)^l, the original absolute value is at most
  3^(n-1)(C^4+max(1,S_(n-1))^4) times the coefficient 1-norm of
  Q_1,...,Q_4. Thus an integral representative with nonzero J(C)
  below the resulting allowance contradicts the same unchanged source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:20:00Z
updated: 2026-10-29T11:47:28Z
---

# The full dyadic coefficient profile in a native original value

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12288_native_dyadic_profile_content/_proof|_proof]]: A finite minimum over the complete power coefficients gives a native value divisor, and a supporting affine valuation profile gives an explicit stronger allowance.

***

The [proof](_proof.md) uses every power coefficient in the tail.
An affine valuation profile gives an extra gamma*n-O(1) bits of
divisibility. A bound obtained only by truncating F at n/4 can retain
less of this content.

**Standing.** Author-recorded proof, tier 0. The conclusion is a
divisor and a conditional integer consumer. It selects no nonzero
image and supplies no bound on an integral coefficient lift.

The full image correction remains the distinct issue in
[[theory/g1_tower/L12286_native_whole_image_correction_gap/_index|the whole-fiber obstruction]].
The
[[theory/g1_tower/L12287_native_jet_modular_exponent/_index|jet-cokernel exponent bound]]
does not turn this value divisor into an image-price bound.

## Roadmap

The content bound and its finite certification are complete at author
standing. The open step is to produce an affordable nonroot image at
the same orders, paying its entire integral fiber.
