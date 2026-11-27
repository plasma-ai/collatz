---
name: theory/g1_tower/L12388_unit_jet_head_cost
desc: Unit leading ideals and rank-two images coexist with arbitrarily costly old heads on complete positive finite sources.
tags: []
sources: []
id: L12388
statement: |
  Fix integers r>=1,d>=2 and (p,eta) in {(3,1),(3,-1),(5,1)}.
  The shortcut parity word E O E^r O^d E O has a positive integer
  realizer. Its full odd-index source of order N=d+2 is
  F=eta(1+M z+L z^(d+1)), M=2(2^r-1), L=2^(r+1).
  At grade n=d+1 the complete integral contact lattice has leading
  ideal Z and rank-two image at z=2/p. Every contact with Q(0)!=0
  has coefficient l1 norm at least (M+2)|Q(0)|, hence at least
  2^(r+1). This also holds after full polynomial primitive division.
  The contact (1-L z^(d+1),eta(1+M z)) has norm 2^(r+2), Q(0)=1,
  and an independent full contact (z,eta(z+M z^2)). Thus fixed grade
  and a unit leading ideal give no bound independent of the old head.
  For the ternary positive map the O^d run has checkpoint depth d;
  no corresponding quinary depth identity or infinite H1 realizer is asserted.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T19:50:00Z'
updated: 2026-10-29T19:56:01Z
---

# theory/g1_tower/L12388_unit_jet_head_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12388_unit_jet_head_cost/_proof|_proof]]: Two literal contact rows force the old-head norm, while an explicit pair proves unit jet and independent image.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a literal
finite-source construction and a two-row norm inequality. It does not
refute any estimate conditioned on the full actual H1 hypothesis.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|complete evidence entry point]],
which reconstructs 24 signed, ternary and quinary instances and the
inflated-relation cancellation control.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/block_phases|The block-phase argument]]
uses this family to distinguish an integral leading index from the price
of its complete coefficient lift.

## Roadmap

The stated old-head obstruction is proved at author scope. An actual-H1
estimate may use additional arithmetic structure not present in this family.
