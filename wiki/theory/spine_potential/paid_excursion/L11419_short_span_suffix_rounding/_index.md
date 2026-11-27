---
name: theory/spine_potential/paid_excursion/L11419_short_span_suffix_rounding
title: "L11419: Rounding inside a short integer span"
desc: "A robust real positive point in a short integer kernel span gives an explicit integer height bound without clearing the real point denominator."
tags: []
sources: []
id: L11419
statement: |
  Fix coprime integers p>q>=2, beta=q/p, and integer vectors b^(1),...,b^(r)
  in the kernel of one complete h-row digit bank, all of degree <=K.
  Let L_j(c)=sum_(l=j)^K c_l beta^(K-l) and
  R=(1/2)sum_i ||b^(i)||_infinity. Suppose v=sum a_i b^(i)
  satisfies ||v||_infinity=1 and eta=min_(0<=j<=K)L_j(v)>0.
  Set E_j=(1/2)sum_i |L_j(b^(i))|,
  T=floor(max_j E_j/L_j(v))+1 and n_i=floor(Ta_i+1/2).
  Then c=sum_i n_i b^(i) is an integer vector in the same kernel,
  all L_j(c)>0, and ||c||_infinity<=R/((1-beta)eta)+1+R.
  No completeness of the selected span is assumed. On one hypothetical
  infinite positive native source, unbounded horizons with r=O(h),
  K<=kappa h+O(1), max ||b^(i)||<=exp(bh+o(h)),
  eta>=exp(-ah-o(h)), a,b>=0, and
  a+b+kappa log(p/q)<log q would exclude that source.
status: proved
tier: 0
depends_on: ["L11418"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:05:34Z
---

# L11419: Rounding inside a short integer span

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11419_short_span_suffix_rounding/_proof|_proof]]: A robust real positive point in a short integer kernel span gives an explicit integer height bound without clearing the real point denominator.

***

The conditional source consumer uses [[theory/spine_potential/paid_excursion/L11418_integer_suffix_conic_selection/_index|L11418 to recover and price the primitive filter]]. The joint short-span height and normalized margin estimate remains open.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence/_index|exact retained witnesses]] check finite constructions and controls. They imply no unproved asymptotic estimate and confer no independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/_index|whole-source sketch and joint height-margin gap]] distinguish this result from the open native exclusions and L529.
