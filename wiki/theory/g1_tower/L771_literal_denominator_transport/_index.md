---
name: theory/g1_tower/L771_literal_denominator_transport
desc: |
  The derivative of a collinear literal polynomial pair gives
  an outside-{2,3} denominator certificate. Integral polynomial
  row combinations can only decrease it. Constant integer-span
  saturation strengthens it without increasing degree or height;
  unit affine transport and numerator carries preserve it.
tags: []
sources: []
id: L771
statement: |
  Let S=Z[1/6], let q be a unit of S, and let
  v=(p,q_1), w=(u,q_2) belong to S[z]^2. Suppose
  (q_1(q),q_2(q))!=(0,0) and Delta(q)=0, where
  Delta=p q_2-u q_1. Put J=Delta'(q). For each prime l
  outside {2,3}, put
  g_l=min(v_l(q_1(q)),v_l(q_2(q))) and
  b_l=max(g_l-v_l(J),0), using v_l(0)=infinity and
  b_l=0 when J=0. Define C(v,w;q)=product_l l^b_l.

  Then C is a finite positive integer and divides the reduced
  denominator of the common evaluated value, defined using
  either row with nonzero denominator value. If T is a
  two-by-two matrix over S[z] and det T(q)!=0, then
  C(T(v,w);q) divides C(v,w;q). There is equality when
  det T(q) is a unit of S. If det T(q)=0 and the transformed
  denominator-value vector is nonzero, its certificate is one.

  The certificate is unchanged by each of these operations:
  (i) simultaneously replace both rows (p_i,q_i) by
  (a(z)p_i+b(z)q_i,q_i), with a,b in S[z] and a(q) a
  unit of S; (ii) substitute c z for z in both rows and
  replace the evaluation point q by q/c, with c a unit of S;
  (iii) add (z-q)h_i(z) to the numerator of each row,
  with h_1,h_2 in S[z].

  Moreover suppose v,w have integer coefficients and are linearly
  independent over Q as coefficient vectors. Let L be their
  rank-two integer coefficient span and Lsat its saturation
  (span_Q L) intersect Z^N, where coefficients of both entries
  through their maximum degree are included in N coordinates.
  There is a Z-basis v*,w* of Lsat with maximum degree and
  coefficient height no greater than the corresponding maxima
  for v,w. Its certificate is divisible by C(v,w;q). Writing
  I=[Lsat:L], its determinant is plus or minus Delta/I, so
  every root multiplicity of a nonzero determinant is preserved.
  Any shared homogeneous rational linear coefficient conditions, including
  formal contact with a fixed rational-coefficient series,
  are preserved as well.

  These are algebraic conclusions about a supplied polynomial
  pair. Saturation preserves existing degree, height and contact
  bounds; no growing-certificate supplier or irrationality
  conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T01:00:19Z
updated: 2026-10-21T01:00:19Z
---

# theory/g1_tower/L771_literal_denominator_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L771_literal_denominator_transport/_proof|_proof]]: Primewise denominator valuations and the adjugate identity
prove certificate monotonicity. Determinant differentiation
gives invariance under affine transport, point rescaling
and numerator carries. A bounded fundamental parallelogram
prices constant-span saturation.

***

## Conventions and scope

Rows are ordered numerator first, denominator second. A matrix
T acts by polynomial linear combinations of the two rows.
All valuations in the statement are valuations of evaluated
rational numbers. The denominator of zero is one.

One denominator value may vanish. Collinearity then makes
that row's numerator value vanish too; the other row defines
the common value. A pair whose two denominator values both
vanish is outside the statement. A repeated determinant root
has J=0 and the empty certificate C=1.

## Significance

For the literal rows `(-(D-2^d)P,DQ)` and
`(-(D-2^d)U,DV)` at q=2^a/3^d, this certificate is the
outside-{2,3} part of the denominator divisor in
[[theory/g1_tower/L770_value_discounted_evaluation_repair/_index|L770's
simple-root exit]]. This identification is algebraic; L770's
irrationality implication is not a premise of this claim.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/joint_image_and_transport|arithmetic
application]] shows that actual affine prefix transport has
unit multiplier in S. Transporting one pair, taking integral
polynomial combinations and applying numerator carries cannot
make its certificate grow. Constant integer-span saturation is
a priced division that can strengthen it without increasing
degree or height. Polynomial-factor removal and independently
supplied rows have separate obligations. No uniform arithmetic
cover is inferred.

## How to verify

Read [_proof.md](_proof.md), which proves the denominator
divisibility, the two valuation inequalities for a row change,
all three invariances, and the bounded-parallelogram saturation
argument. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/_index|arithmetic-cover
evidence]] includes strict-loss, unit-change and prefix-transport
controls. Finite checks are not premises of the theorem.

## Current standing

Complete author-recorded proof by Plasma AI, tier 0. No
independent verification or formal proof is retained. The
proof is elementary and has no substantive claim dependency.

## Roadmap

The stated algebraic theorem is complete. Its application to
the arithmetic cover may first saturate a constant two-row
span at no degree or height cost. It still needs a supplier
of growing certificates after this operation, a priced
polynomial division, or rows outside the transported generated
module. Those suppliers remain open.
