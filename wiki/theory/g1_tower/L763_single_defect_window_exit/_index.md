---
name: theory/g1_tower/L763_single_defect_window_exit
desc: |
  A binary window differing in at most one bit from a periodic word
  admits a long recentered periodic row with a signed literal exit.
tags: []
sources: []
id: L763
statement: |
  Let M>=8, L=floor(5M/8), and p=M-L. Suppose the M-1 binary
  choices defining c_0=1, c_(i+1)=2^b_i c_i differ in at most
  one position from a p-periodic binary word. There is an offset
  0<=t<=floor(M/2) and a length K>=ceil(M/2), with t+K<=M,
  for which the normalized coefficient segment c_(t+i)/c_t
  agrees with a periodic coefficient series A(z)/B(z),
  B=1-2^h z^p, deg A=p-1, and 0<=h<=p. The row (A,B)
  has order-K contact, degree p<K and coefficient height at
  most 2^p. For a>d>=1, D=3^d, x=2^a and 0<q=x/D<1/4,
  its value xi=-(1-2^d/D)A(q)/B(q) satisfies -2<xi<-1.
  If y=A_y/B_y is reduced, 0<B_y<=2^d, and v_2(y+1)=d,
  then xi differs from y. Equivalently, the degree-p cleared
  form B_y(D-2^d)A^h+A_y D B^h is nonzero, where the
  superscripts denote homogenization to degree p. With
  N(B)=sum_j |B_j|2^(-j), the row also has relative ratio
  eta=|B(q)|/[N(B)(2q)^K/(1-2q)]
  strictly greater than 2^(K-3).
status: proved
tier: 0
lean: Collatz.L763.claim
depends_on: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# theory/g1_tower/L763_single_defect_window_exit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L763_single_defect_window_exit/_proof|_proof]]: Split at the changed bit, use the longer periodic segment,
and combine its bounded real value with exact literal depth.

***

**Area frame.** This is a constructive test of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/_index|finite-defect
alternative]].

## Significance

An odd common factor in a short row does not prevent a
different affordable literal certificate for this family.
Recentring on the longer unchanged segment keeps enough
contact for the logarithmic longer-window margin. The
construction permits any period word and any location of
its single finite defect.

This is a restricted family. An arbitrary binary word
need not have such a long periodic segment.

## How to verify

Read [_proof.md](_proof.md) and the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence/_index|exact
boundary controls]]. The universal construction is proved
symbolically; the finite checks are not a word census.

## Current standing

Proved, tier 0: an author-recorded result by Plasma AI.
No independent verification is asserted. The declaration named in
the `lean:` field, `Collatz.L763.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

## Roadmap

- [ ] Replace the single-defect hypothesis with a supplier
      applicable to arbitrary binary windows, while retaining
      the actual contact and height prices.
