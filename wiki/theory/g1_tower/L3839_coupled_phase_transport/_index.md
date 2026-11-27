---
name: theory/g1_tower/L3839_coupled_phase_transport
desc: Two original toll directions admit an exact signed three-group transfer, a finite congruence optimizer with a tail bound, and a positive completed-block witness.
tags: []
sources: []
id: L3839
statement: |
  Write out_q(n)=|n|/(2^v2(n) q^vq(n)). For an integer zero
  relation with nonzero coordinates, let g be its full gcd,
  H=max_i |x_i/g|, W=product_i out_q(x_i/g), R=H/W and
  Phi=log2(R). Nondegenerate means no nonempty proper zero subsum.
  Let q in {3,5}, z=t0+...+tm>0, with all t_i nonzero integers,
  and choose tA among t1,...,t_(m-1), tB=tm. Assume t0 is odd,
  nu=vq(z)=vq(tB)<=pA=vq(tA)<=vq(t0), and
  0<=v2(tA)<b=v2(tB)<N=v2(z). Fix G|out_q(z), G>0,
  E=out_q(z)/G, D=out_q(tB)/gcd(G,out_q(tB)), T=2^N E,
  C=sigma 2^b D q^r, r>=1, sigma in {-1,1}.
  For h>=max(1,pA-nu) and w odd prime to q with gcd(w,E,D)=1,
  put A=q^h w, B=T-A-C. Integral original transfers
  Y0=t0+a tA, Y1=sum middle-a tA+beta tB, Y2=(1-beta)tB
  with (Y0,Y1,Y2)=G q^nu(A,B,C) exist exactly when
  G q^(h-(pA-nu))w=t0/q^pA modulo |tA|/q^pA.
  Their full gcd is Gq^nu, they are nondegenerate, and
  H/W=max(T,|A|,|B|,|C|)/(E D |w B|).
  For each fixed h,r,G,sigma and direction, nearest admissible progression
  points on either side of 0 and (T-C)/q^h suffice to optimize over w.
  For q^h>=2max(T,|C|,|T-C|), H/W<=2/(ED).
  The retained completed deep fixture has an exact transfer in this class
  with 16<R_original<32 and 1024<R_transformed<2048.
  This is an existence witness and a scoped phase-tail bound, not a global
  optimum over terminal phases, endpoint divisors or all signed matrices.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:36:57Z
---

# theory/g1_tower/L3839_coupled_phase_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3839_coupled_phase_transport/_proof|_proof]]: Proof and scope of L3839.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the statement above; it supplies no proof of L527 and no independent
verification of an imported arithmetic theorem.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/_index|joint transport sketch]] explains the role of
this result and the remaining support-dependent norm-loss gap.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|finite evidence]] checks the stated algebraic
identities, retained integer examples and controls, within its declared domains.

## Roadmap

The stated operation and finite witness are established. A support-dependent preservation theorem on the same actual H1 prefixes remains open.
