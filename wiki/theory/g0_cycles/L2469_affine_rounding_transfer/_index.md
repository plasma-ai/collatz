---
name: theory/g0_cycles/L2469_affine_rounding_transfer
desc: "Conditional affine rounding with a whole-conductor guard, an exact unshifted-strip obstruction, and a shifted carry certificate."
tags: []
sources: []
id: L2469
statement: |
  Let q>=3 and c be odd integers, q positive, and let a positive ordinary
  odd cycle satisfy q*x_i+c=2^e_i*x_(i+1), with e_i>=1, total A,
  K rows and Delta=2^A-q^K. Choose integers a,d>0 and b. Suppose cyclic
  integers r_i,s_i satisfy 0<=r_i<d, s_i>=0,
  2^e_i*r_(i+1)=q*r_i+a*c+b*(2^e_i-q)-d*c*2^s_i,
  f_i=e_i+s_(i+1)-s_i>=1, and gcd(d,Delta)=1.
  Then z_i=floor((a*x_i+b)/d)>0 has v2(z_i)=s_i, and
  y_i=z_i/2^s_i is a positive ordinary target with exponents f_i
  and the same K,A. Its numerator satisfies
  d*2^s_0*c*N_t=a*c*N_s+(b-r_0)*Delta.
  On a primitive binary source, nonconstant labels constant across
  every source-one row strictly reduce primitive exits. For the
  specified K29,A46 rational source of L2466, none of its 293
  normalized height-two admitted targets fits an unshifted unit strip;
  exactly one fits a common affine offset. The displayed dyadic
  integer-remainder certificate realizes that shifted target and saves
  eight exits. The rational certificate is not an ordinary cycle.
  No universal ordinary-source admission theorem is asserted.
status: proved
tier: 0
depends_on: [L2466]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:03:01Z
---

# theory/g0_cycles/L2469_affine_rounding_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2469_affine_rounding_transfer/_proof|_proof]]: Exact affine-floor transfer and rank hypotheses, complete finite strip tests, and the shifted dyadic carry certificate.

[[theory/g0_cycles/L2469_affine_rounding_transfer/evidence/_index|evidence/]]: Exact simple-cycle censuses, all 293 height-two strip optimizations, a dyadic carry certificate, and the native controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies
the conditional transfer, its exact integrality and rank hypotheses,
and the finite obstruction and repair. The [evidence](evidence/_index.md)
rebuilds every stated finite domain and the native comparison cycles.
There is no independent examination or proof of L526.

**Dependency roles.** The transfer algebra is derived here.
[[theory/g0_cycles/L2466_layered_exit_redistribution/_index|L2466 supplies
the complete height-two target set]] for the fixed rational source;
its retained exact enumeration is consumed in the finite strip test.
The [[research/g0_cycles/integral_return_folding/layered_selection|whole-source
selection sketch]] states why this construction needs a separate
ordinary-source supplier before it can exclude additional cycles.

## Roadmap

The conditional construction and stated finite facts are complete at
author standing. Existence of a useful cell on every ordinary source,
nonbinary rank control, and language and height bounds remain open in
the linked research sketch.
