---
name: theory/g1_tower/L3840_high_phase_norm_family
desc: A four-coordinate fixed-source signed construction retains a linear clock at an exponential relative-phase height price.
tags: []
sources: []
id: L3840
statement: |
  Write out_q(n)=|n|/(2^v2(n) q^vq(n)). For an integer zero
  relation with nonzero coordinates, let g be its full gcd,
  H=max_i |x_i/g|, W=product_i out_q(x_i/g), R=H/W and
  Phi=log2(R). Nondegenerate means no nonempty proper zero subsum.
  For q in {3,5}, b>=3, N>=1 and r>=1 with q^r>=2^(N+1),
  put d=2^(b-2), D=(q^d-1)/2^b, T=2^N,
  A=q^(r+d), B=T-q^r, C=-2^b q^r D. Then A+B+C=T,
  D is positive odd and prime to q, the full relation is primitive and
  nondegenerate, H=q^(r+d), and
  H/W=2^b/[(1-q^(-d))(1-T/q^r)], so b<Phi<b+2.
  Its log2(H)=(r+2^(b-2))log2(q).
  Whenever an original row satisfies L3839's phase/divisibility hypotheses
  and its chosen first toll has dyadic valuation zero and both chosen
  tolls have outside coefficient one,
  full endpoint capture and sufficiently large r give an integral lift
  of this construction retaining the same source column and endpoint.
  Fixed positive, negative-toll and multiplier-five cycle sources realize
  such prefixes with b growing. Thus bounded output count alone gives
  no height-free sublinear norm bound even at a fixed integer source.
status: proved
tier: 0
depends_on: [L3839]
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:36:57Z
---

# theory/g1_tower/L3840_high_phase_norm_family

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3840_high_phase_norm_family/_proof|_proof]]: Proof and scope of L3840.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the statement above; it supplies no proof of L527 and no independent
verification of an imported arithmetic theorem.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/_index|joint transport sketch]] explains the role of
this result and the remaining support-dependent norm-loss gap.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|finite evidence]] checks the stated algebraic
identities, retained integer examples and controls, within its declared domains.

**Dependency roles.** [[theory/g1_tower/L3839_coupled_phase_transport/_index|L3839]]
supplies the original-column transfer operation used to lift the constructed
relation while preserving its integer source and endpoint.

## Roadmap

The norm gain and its height price are explicit. A different intrinsic comparison needs its full coefficient and height costs; no H1 preservation theorem follows.
