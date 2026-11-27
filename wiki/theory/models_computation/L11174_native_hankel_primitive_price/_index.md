---
name: theory/models_computation/L11174_native_hankel_primitive_price
title: "Primitive price of source-affine native Hankel determinants"
desc: "Quadratic rescaling forces quadratic two-content; the remaining price is an exact inverse scalar with all odd denominator cost retained."
tags: []
sources: []
id: L11174
statement: |
  For one positive native path as in L11171, set y_j=x_j/a^o_j,
  s_j=2^j y_j-x_0, H_n=(y_(i+j+1))_(0<=i,j<n), and
  Delta_n=det H_n, n>=1.
  The polynomial T_n(X)=det(X+s_(i+j+1)) is affine. Clear its full
  coefficient denominators by the least positive D, which is odd, to
  obtain A X+B. Both A and B are divisible by 2^((n-1)^2), and
  A x_0+B=D 2^(n^2) Delta_n. For g=gcd(A,B)>0,
  the rescaling-only primitive precision n^2-v2(g) is at most 2n-1;
  extra v2(Delta_n) is not included in that upper bound.
  When Delta_n is nonzero, put v_i=2^(n-1-i), R=v^t H_n^(-1)v=p/q
  in lowest terms with q>0, and M=2n-1. Up to overall sign the primitive
  original pair is (p,2^M q-x_0 p)/2^c, where c=min(v2(p),M), or c=M
  if p=0. Its exact valuation is M-c+v2(q). Its paid gain is
  M+v2(q)-log2(x_0|p|+|2^M q-x_0 p|)<=-log2 odd(q), with equality
  exactly when 0<=x_0 p<=2^M q. If s_n is the largest local Smith
  exponent of H_n at 2, then v2(q)<=s_n. On the cofinal unit orders
  of L11172, q is odd and every local Smith exponent is zero.
status: proved
tier: 0
depends_on: ["L11171", "L11172"]
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:16:00Z
---

# Primitive price of source-affine native Hankel determinants

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11174_native_hankel_primitive_price/_proof|_proof]]: Rank-one source extraction, exact compulsory content, reduced inverse scalar and largest local Smith pole.

***

**Dependency roles.** [[theory/models_computation/L11171_native_source_modules/_index|L11171 supplies the complete native identities and primitive divisibility]]; [[theory/models_computation/L11172_native_unit_hankel_orders/_index|L11172 supplies cofinal unit orders at the unchanged source]].

The [proof](_proof.md) establishes exactly the displayed statement.
The [[theory/models_computation/L11176_native_useful_height/_index|useful height supplier]] remains open; this result
does not exclude a divergent source or a nontrivial cycle.

**Verification.** Author-recorded, tier 0. The shared
[[research/models_computation/native_source_modules/evidence/_index|exact finite evidence]]
checks the retained native interfaces and all four signed/quinary control cycles.
No independent examination or Lean proof is claimed.

## Roadmap

The stated algebraic or selection result is complete. Its application still
requires the original-source height and occurrence obligations in the
[[research/models_computation/native_source_modules/argument|full argument]].
