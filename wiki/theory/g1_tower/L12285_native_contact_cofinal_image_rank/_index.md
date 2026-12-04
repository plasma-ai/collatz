---
name: theory/g1_tower/L12285_native_contact_cofinal_image_rank
title: Cofinal full rank of the native contact image
desc: Three powers of a nonrational series force surjectivity of the lower-cap contact jets at sufficiently large scalar Hankel normal orders, giving five independent original images at the exact native degree bounds.
tags: []
sources: []
id: L12285
statement: |
  Let F=sum c_l z^l be a nonrational formal series over Q, and let q be a nonzero
  rational number. For infinitely many n>=3, the coefficient image
  (Q_0(q),...,Q_4(q)) of the rational tuples with deg Q_0<=n-1,
  deg Q_j<=n-2 for 1<=j<=4, and sum Q_j F^j=O(z^(2n-2)) is Q^5.
  More precisely, put s=ord_z(F-c_0). This holds at n=k+1 whenever
  k>=2s and det(c_(i+j+1))_(0<=i,j<k) is nonzero. At each such k,
  the map (R_0,...,R_3) -> sum R_j F^j modulo z^(2k), with
  deg R_0<=k-1 and deg R_j<=k-2 for 1<=j<=3, is surjective.
  If F has integer coefficients, clearing denominators yields five
  rationally independent integral contact images at the same orders.
  No coefficient height, image index, or integral correction bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:59:37Z
updated: 2026-12-04T02:12:50Z
---

# Cofinal full rank of the native contact image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12285_native_contact_cofinal_image_rank/_proof|_proof]]: Scalar Hankel normality, a three-power polynomial identity, and fixed-order division by z-q prove the full native image-rank statement without a height estimate.

***

The [proof](_proof.md) keeps the contact order fixed while lowering every
polynomial degree cap by one. A common annihilator would approximate
the first three powers of F too well and force a constant quadratic
in F to vanish beyond its possible order.

**Standing.** Author-recorded proof, tier 0. The statement is qualitative;
neither independent review nor an affordable representative is supplied.

At q=2/3, multiplying all five evaluations by 3^(n-1) and changing
the signs of the odd coordinates gives the original polynomial image.
Its five independent members cannot all vanish at one fixed source C.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/graded_specialization|original-source consumer]]
still requires their integral coefficient prices at those same orders.
The [[theory/g1_tower/L10462_normal_fixed_source_escape/_index|adjacent scalar construction]]
supplies a separate qualitative escape result; it is not a premise here.

## Roadmap

The stated full-rank conclusion is complete at author standing. A cofinal
bound for a selected integral image class remains open in the original-source
application to L527.
