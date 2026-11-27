---
name: theory/spine_potential/paid_excursion/L11418_integer_suffix_conic_selection
title: "L11418: Integer positive-suffix selection"
desc: "Nonnegative weighted suffixes characterize primitive native conic filters and give a conditional height-rate consumer."
tags: []
sources: []
id: L11418
statement: |
  Let p>q>=2 be coprime, rho=p/q, and let primitive c in Z[x]
  have degree K>=1. Put s_j=sum_(l=j)^K c_l rho^(l-j).
  There are integers C>0, b_j>=0, gcd(C,b)=1 and g>0 with
  C+(qx-p)sum_(j<K)b_j x^j=g c(x) if and only if
  s_0>0 and s_j>=0 for 1<=j<=K. Explicitly put
  U_j=sum_(l=j)^K c_l p^(l-j)q^(K-l), B_j=q^j U_(j+1),
  t=gcd(U_0,B_0,...,B_(K-1)); then C=U_0/t, b=B/t,
  g=q^K/t. If c annihilates the first h digit rows of one fully
  admitted positive integer native source, its complete primitive price
  is the price of L11414. On one fixed infinite positive native source,
  such vectors at unbounded h with K<=kappa h+O(1),
  ||c||_infinity<=exp(tau h+o(h)), tau>=0, and
  tau+kappa log(rho)<log q would contradict that price.
status: proved
tier: 0
depends_on: ["L11414"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:05:34Z
---

# L11418: Integer positive-suffix selection

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11418_integer_suffix_conic_selection/_proof|_proof]]: Nonnegative weighted suffixes characterize primitive native conic filters and give a conditional height-rate consumer.

***

This author-recorded construction uses [[theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate/_index|L11414 for the fully paid positive integer consumer]]. The conditional rate does not assert its own hypotheses on an arbitrary survivor.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence/_index|exact retained witnesses]] check finite constructions and controls. They imply no unproved asymptotic estimate and confer no independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/_index|whole-source sketch and joint height-margin gap]] distinguish this result from the open native exclusions and L529.
