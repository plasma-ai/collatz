---
name: theory/models_computation/L11171_native_source_modules
title: "Complete native contact modules and nonzero differentials"
desc: "Full endpoints give a source-zero module whose differential has a nonzero value, with every denominator and primitive price retained."
tags: []
sources: []
id: L11171
statement: |
  Let a be 3 or 5, b in {-1,1}, and x_0,...,x_M be one positive
  integer shortcut path, M>=1. Put e_j=x_j mod 2, o_j=sum_(i<j)e_i.
  Use either z_j=x_j, c_j=e_j((a-1)x_j+b), or
  z_j=x_j/a^o_j, c_j=b e_j/a^o_(j+1), and E_M=sum_(j<M)c_j X^j.
  The Q[X] module of (A,P) with AE_M-P=0 mod X^M and
  x_0 A(2)+P(2)=0 has basis (1,E_M-z_M X^M),(0,(X-2)X^M).
  Determinant-preserving row reduction to distinct leading positions
  gives pivot degrees summing to M+1.
  The differential of its rows has source value -2^M and contact M-1;
  its module remainder has each pivot component below that pivot degree.
  After complete denominator clearing and polynomial-content division it
  is an integral primitive pair with nonzero value divisible by 2^(M-1).
  For its entire original affine content h, division gives a primitive
  nonzero original value with valuation at least M-1-v2(h), and its
  ordinary triangle price pays that divisor whenever this exponent is nonnegative.
status: proved
tier: 0
lean: Collatz.L11171.claim
depends_on: []
created: 2026-10-29T06:00:00Z
updated: 2026-11-24T18:27:42Z
---

# Complete native contact modules and nonzero differentials

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11171_native_source_modules/_proof|_proof]]: The endpoint identity, full module basis, differential value and complete primitive price.

***

The [proof](_proof.md) establishes exactly the displayed statement.
The [[theory/models_computation/L11176_native_useful_height/_index|useful height supplier]] remains open; this result
does not exclude a divergent source or a nontrivial cycle.

**Verification.** Author-recorded, tier 0. The shared
[[research/models_computation/native_source_modules/evidence/_index|exact finite evidence]]
checks the retained native interfaces and all four signed/quinary control cycles.
The declaration named in the `lean:` field, `Collatz.L11171.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
and no independent examination is claimed, so the card stays author-recorded
(tier 0).

## Roadmap

The stated algebraic or selection result is complete. Its application still
requires the original-source height and occurrence obligations in the
[[research/models_computation/native_source_modules/argument|full argument]].
