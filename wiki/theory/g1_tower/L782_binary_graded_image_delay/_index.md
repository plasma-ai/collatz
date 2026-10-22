---
name: theory/g1_tower/L782_binary_graded_image_delay
desc: |
  Dividing the evaluated common content of an affordable binary
  contact row can require a linear increase in degree, even with
  no height restriction. The obstruction persists under a combined
  sublinear degree increase and contact loss. Its periodic models
  are positive and bounded, so it does not obstruct the full cover.
tags: []
sources: []
id: L782
statement: |
  Let t=4m, where m is a positive integer not divisible by five,
  and set gamma=2^t. Let the binary choices repeat 1^t 0^t,
  let c_0=1 and c_(i+1)=2^(b_i)c_i, and put H=sum c_i z^i.
  Define A=sum_(i=0)^(2t-1) 2^min(i,t) z^i and B=1-gamma z^(2t),
  so H=A/B. Let q=x/D be a reduced positive rational number,
  with x>=2, gcd(5,xD)=1, and q modulo five in {2,4}.
  Let 2t<=L<M-t-2 and put r=z^(L-2t)(A,B).

  Both coordinates of E_L(r) are divisible by five, where
  E_j(P,Q)=(D^j P(q),D^j Q(q)). Nevertheless, for every j>=L
  and K<=M satisfying j+t+2<K, there is no integer polynomial
  row u of degree at most j, of any coefficient height, such that
  u has contact K with H and u(q)=r(q)/5. The same exclusion
  holds for u(q)=a r(q)/5 with any integer a prime to five.
  Contact K means that QH-P has order at least K at zero.

  A lift of r(q)/5 does exist at degree M with contact M;
  no affordable height is asserted for this lift. In particular,
  if j=L+s and K=M-e, a lift requires
  s+e>=M-t-2-L. Taking L=floor(5M/8) and
  t=3M/16+O(1), subject to the displayed conditions on t,
  makes this necessary combined slack 3M/16+O(1).
  The original row has height 2^t and contact M.

  The obstruction occurs at cofinally many actual plateau points
  D=3^d, x=2^(floor(d log_2 3)-2): at least one of every three
  consecutive depths d>=6 has q modulo five in {2,4}.
  At these points 1/8<q<1/4 and 0<H(q)<2.
  The periodic literal models -(1-2^d/D)H(q) are bounded and
  have 3-integral shifted models at every cyclic phase. Their
  periodic extension passes every finite same-depth preceding-run
  comparison; an actual logarithmic plateau supplies only those
  comparisons lying within it. Thus the theorem refutes
  an unconditional graded arithmetic-division supplier, including
  a sublinear combined degree/contact slack, but not a supplier
  restricted to profiles outside the existing bounded-model exit.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T04:42:25Z
updated: 2026-10-21T04:42:25Z
---

# theory/g1_tower/L782_binary_graded_image_delay

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L782_binary_graded_image_delay/_proof|_proof]]: A reduced mod-five rational model forces every sufficiently
low-degree integer contact row onto one evaluated line. Dividing
a binary period row by five leaves that line, giving a linear
lower bound on the degree and contact slack of any lift.

***

## Conventions and scope

Reduction at five takes place in Z_(5), so the denominator D
is a unit. The no-lift assertion concerns the image of the
actual integer contact lattice. It does not assume that any
kernel vector over F_5 has an integer lift. M and K specify
formal contact, whereas L and j specify polynomial degree.

The original row's common evaluated factor five is an arithmetic
factor, not a common polynomial factor being removed. The
homogeneous formulation of the proposed lift is
`E_j(u)=D^(j-L)E_L(r)/5`. All indices in this equation are
fixed as stated. The allowed numerator a is an integer unit
at five; multiplying the target by five would discard the
operation under test.

## Significance

The [[theory/spine_potential/L527_g1_tower_kill/_index|full
realizer exclusion]] is not inferred here.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/graded_image_lifting|graded-image
argument]] distinguishes this obstruction from a relative-gcd lift
of two supplied collinear rows. Relative membership follows from
Bezout, but its representative height is a separate question.
The same account gives an affordable polynomial-factor replacement
on a binary family where every constant-span relative lift is large.

## How to verify

Read [_proof.md](_proof.md). Run the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/_index|arithmetic-cover
evidence]] for prescribed exact polynomial identities, true integer
kernel checks, the divided target's nonzero residue, and an explicit
degree-M lift. The unbounded statement follows from the proof,
not from these finite examples.

## Current standing

Complete author-recorded proof by Plasma AI, tier 0. No independent
verification or formal proof is retained. There are no substantive
claim dependencies. The bounded-model application retains its
separate supplied seed-height assumptions.

## Roadmap

The universal arithmetic-division candidate is refuted at its stated
scope. Selecting useful rows, finding affordable relative lifts,
and covering the remaining binary, externally past-compatible
profiles are unresolved. The bounded periodic examples do not
settle any of those restricted questions.
