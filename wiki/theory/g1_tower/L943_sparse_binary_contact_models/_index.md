---
name: theory/g1_tower/L943_sparse_binary_contact_models
title: Sparse binary contact models have a bounded comparison
desc: |
  Strict surplus contact forces a denominator with at most four
  terms to have constant coefficient one and dyadic coefficients
  within their binary bounds. Three terms are impossible. The same
  integer row has small error, full restored contact and a width bound.
tags: []
sources: []
id: L943
statement: |
  Let M>=m>=1, c_0=1 and c_(i+1)/c_i in {1,2} for
  0<=i<M-1, and put H_M(z)=sum_(i<M)c_i z^i.
  Let P,Q be coprime integer polynomials of joint integer
  content one, Q(0)!=0, and QH_M-P=0 mod z^m.
  Put p=max(deg P,deg Q), s=deg Q and assume m>p+s.
  If Q has at most four nonzero coefficients, then it has
  one, two or four. After a simultaneous sign change,
  Q(0)=1, and every nonzero coefficient Q_j is
  epsilon_j 2^e_j with epsilon_j in {-1,1} and 0<=e_j<=j.
  In the four-term case exactly two coefficients have each sign.
  The ordinary joint coefficient height of (P,Q) is at most
  4 times 2^p. For every 0<q<1/4, with r=2q and
  N(Q)=sum_j |Q_j|2^(-j), one has
  Q(q)>=1/4, N(Q)<=4 and
  |H_M(q)-P(q)/Q(q)|<=16 r^m/(1-r).
  The integer row R=z^(M-m)(P,Q) has contact at least M,
  degree at most p+M-m, and the same height bound.
  Its denominator R_Q satisfies
  |R_Q(q)|/N(R_Q)>=r^(M-m)/16.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T22:35:48Z
updated: 2026-10-21T22:35:48Z
---

# Sparse binary contact models have a bounded comparison

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L943_sparse_binary_contact_models/_proof|_proof]]: Surplus contact makes the support relation unique. Binary transitions
exclude three terms. Three independent compressed rows balance the
four-term relation, giving dyadic coefficient, height and error bounds.

***

**Conventions.** Coprime means no common nonconstant factor over
Q. Joint integer content one means that the gcd of all integer
coefficients of both polynomials is one. Contact is coefficient
vanishing at zero. The number of terms counts nonzero coefficients,
independently of the polynomial's degree. Heights are ordinary joint
coefficient heights. The exponent m is supplied contact and need not
be the maximal contact.

**Scope.** This is a theorem for every binary prefix satisfying the
stated sparse-denominator and strict contact hypotheses. It does not
assume that an infinite continuation of P/Q stays binary. It supplies
no assertion that an arbitrary cheap common model has at most four
terms. Five-term complete contact lines can violate its coefficient
bound, as the linked research construction proves.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/sparse_models|same-row supplier composition]]
uses this result at denominator degrees proportional to the contact.
The error bound is uniform over the entire evaluation band. The restored
integer row retains its degree, full contact and original price; no
condition number or inverse-width rounding is charged.

## How to verify

Read [_proof.md](_proof.md). The proof uses the rank of the complete
tail equations on the actual support, consecutive binary transitions,
and a four-column calculation. It is not inferred from a finite census.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|exact evidence]]
checks the support-rank and compressed-row identities, a boundary
where strict surplus fails, complete four- and five-term contact lines,
and the original contact, height, error, literal and integer-weight
conditions on the same row.

## Current standing

Proved, tier 0: author-recorded mathematics by Plasma AI.
The proof and executable controls have author checks only.
No independent review, grade, Lean verification or resolution of
the arbitrary binary supplier or L527 is asserted.

## Roadmap

The stated sparse-model result is closed at author standing.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|supplier sketch]]
retains common models with at least five terms and the separate
formally rank-two span with collinear evaluations.
