---
name: theory/spine_potential/paid_excursion/L11416_native_primitive_conic_price
title: "L11416: Native primitive conic price"
desc: "The open source-dependent upper estimate pays both the primitively reduced source coefficient and the full terminal mass."
tags: []
sources: []
id: L11416
statement: |
  For each (p,q,r) in {(9,8,0),(2187,2048,0),(243,128,106)},
  suppose one fixed positive integer v_0 admits an infinite binary
  recurrence qv_(n+1)=pv_n+r+e_n. Put d=p-q and Z_0=dv_0+r.
  At unbounded h there exist K>=1, integers C>0 and b_j>=0,
  gcd(C,b_0,...,b_(K-1))=1, with
  sum_(j<K)(p e_(i+j)-q e_(i+j+1))b_j=C e_i for all i<h,
  such that, writing c_raw=C+(qx-p)sum_j b_j x^j,
  g=gcd(coefficients(c_raw)), a_h=sum_j b_j e_(h+j),
  one has (Z_0+1)C/(g q^h)+min(delta(c_raw),(p-q)a_h)/(g p^h)<1.
  Every horizon uses this one unchanged original and all h+K digits.
status: open
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:49:20Z
---

# L11416: Native primitive conic price

[[theory/spine_potential/paid_excursion/_index|..]]

***

No estimate of the stated strength is proved. [[theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate/_index|The conic source consumer]] contradicts the displayed strict price even at one admitted horizon. Conversely, if none of the three positive infinite native sources exists, the assertion is vacuous. This optional all-source supplier is B-equivalent through its consumer and vacuity. No B=>L529 bridge or strictly weaker classification relative to L529 is supplied.

[[theory/spine_potential/paid_excursion/L11415_finite_native_cone_existence/_index|Finite cone existence]] removes sign and feasibility at width O(h log h), but its elementary Cramer estimate leaves factorial cost. Real LP mass minimization does not bound the primitive integer price.

[[theory/spine_potential/paid_excursion/L11418_integer_suffix_conic_selection/_index|Integer suffix selection]] recovers C,b,g directly from a primitive integer kernel vector. [[theory/spine_potential/paid_excursion/L11419_short_span_suffix_rounding/_index|Short-span rounding]] gives an explicit height bound without clearing a real point denominator. Its open supplier jointly bounds the chosen integer-span heights and the coefficient-normalized real suffix margin on unbounded horizons of one unchanged source. A lower bound for g alone does not pay the terminal mass, and a real point outside the short span does not pay its integer direction.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence/_index|exact primitive-selection evidence]] and [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/_index|finite cone evidence]] replay finite witnesses and controls. Neither supplies the missing asymptotic estimate or an independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/_index|whole-source sketch and joint height-margin gap]] separate the conditional construction from the open native exclusions and the remaining all-changing-core L529 price.
