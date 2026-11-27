---
name: theory/models_computation/pair_trace/L7763_uniform_joint_root_certificates
desc: "Open construction problem: one fixed source admits four-step digit-polynomial certificates at all live horizons with a common finite coefficient bound and a fixed Jensen radius."
tags: []
sources: []
id: L7763
statement: |
  For every positive integer m there are a radius 0<R_m<1, a finite
  constant M_m, and a finite or countable pairwise coprime polynomial
  bank, partition, chosen roots and positive root weights as defined
  in L7762, all fixed independently of the horizon, with the following
  property. For every finite H there are coefficients a,b,c_P and
  gamma_plus,gamma_minus satisfying all the coefficient bounds of
  L7762 with M=M_m, with only finitely many nonzero c_P, such that
  for the same ordinary shortcut Collatz source x_u=T^u(m),
  s_(u+4)-s_u+F(x_(u+4))-F(x_u)
  <=(1-gamma_plus-gamma_minus)*log((u+5)/(u+1))
  for every u in {0,4,8,...} with u+4<=H and sigma(m)>u+4.
status: open
depends_on: []
created: 2026-10-27T14:25:00Z
updated: 2026-10-27T17:10:48Z
---

# theory/models_computation/pair_trace/L7763_uniform_joint_root_certificates

[[theory/models_computation/pair_trace/_index|..]]

***

The objects and coefficient bounds are specified by
[[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_index|the joint-root block criterion]].
That proved conditional implication would turn this construction into
a unit-logarithmic Abel bound for every source. The
[[research/spine_potential/fixed_source_phase_discrepancy/joint_root_corrector|complete conditional argument]]
states how the qualified escape consumer then excludes divergence.

This is a sufficient input. Necessity, equivalence to L529, or a strictly
weaker keystone status is not claimed. The finite coefficient lists may
vary with $H$; the common bound, bank and radius may not. No decay of a
Haar-typical word or changing positive-integer realizer supplies it.

## Evidence and limits

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|retained rational certificates]]
cover 56 stated finite source/horizon/radius triples, including 27 and 31
at horizons 22 and 55 and source 63728127 through horizon 375.
Their lower bounds and block inequalities are checked exactly. The data
do not establish one finite $M_m$ on every horizon of an unknown
infinite survivor. The claim remains open and carries no tier.

## Roadmap

The [[theory/models_computation/pair_trace/L7769_sublogarithmic_paid_certificates/_index|paid source-cost construction]]
is a sufficient relaxation: it allows horizon-dependent banks and prices
and pays their actual source values. The present common-cap conjecture
would imply it, but neither arithmetic construction is proved.

Dualize the common-budget block inequalities, retaining each ordered
carry-polynomial transition, and bound the resulting signed advantage
functional for one ordinary source. The first tested choice is
$R_m=9/10$ and block length four. A growing factor count alone incurs
no additional Jensen price, but the sizes of the required coefficients
remain uncontrolled.
