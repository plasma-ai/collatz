---
name: theory/g1_tower/L3207_exact_primitive_clearing_strata
desc: "The saturated original image determines the full clearing denominator and every attainable dyadic clearing stratum."
tags: []
sources: []
id: L3207
statement: |
  Let I be the full-rank integer image matrix of a saturated integral
  coefficient basis at a normal cut. For primitive integer z, its least
  coefficient clearing denominator is L(z)=abs(det I)/gcd(det I,
  det(z,I_2),det(I_1,z)); the full image gcd of that least lift is exactly L.
  Writing g=gcd(entries of I), J=I/g, k=abs(det J), d_2=g*k gives
  L=d_2/gcd(k,(adj J z)_1,(adj J z)_2). Write I=2^s I' with an odd entry,
  r=v2(det I'). If I' has an odd slope and rho_I is its intrinsic image
  residue modulo 2^r, then every primitive odd-slope z=(a,b) has
  delta(z)=v2 L=s+r-min(r,v2(a*rho_I+b)). If both slopes of I' are even,
  delta=s+r. On a frontier of precision H, mismatch at tau<min(H,r)
  gives constant delta=s+r-tau; agreement with H>=r gives delta=s;
  agreement with H<r gives exactly s through s+r-H, all attained even
  under the guard 3|a, 3 not dividing b.
status: proved
tier: 0
depends_on: [L3200]
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:38:54Z
---

# theory/g1_tower/L3207_exact_primitive_clearing_strata

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3207_exact_primitive_clearing_strata/_proof|_proof]]: Author-recorded proof of the saturated original image determines the full clearing denominator and every attainable dyadic clearing stratum.

***

**Standing.** Author-recorded proof, tier 0; no independent verification
or formal proof is claimed. The [proof](_proof.md) gives the full argument.
This result does not settle L527.

## Statement

Let I be the full-rank integer image matrix of a saturated integral
coefficient basis at a normal cut. For primitive integer z, its least
coefficient clearing denominator is L(z)=abs(det I)/gcd(det I,
det(z,I_2),det(I_1,z)); the full image gcd of that least lift is exactly L.
Writing g=gcd(entries of I), J=I/g, k=abs(det J), d_2=g*k gives
L=d_2/gcd(k,(adj J z)_1,(adj J z)_2). Write I=2^s I' with an odd entry,
r=v2(det I'). If I' has an odd slope and rho_I is its intrinsic image
residue modulo 2^r, then every primitive odd-slope z=(a,b) has
delta(z)=v2 L=s+r-min(r,v2(a*rho_I+b)). If both slopes of I' are even,
delta=s+r. On a frontier of precision H, mismatch at tau<min(H,r)
gives constant delta=s+r-tau; agreement with H>=r gives delta=s;
agreement with H<r gives exactly s through s+r-H, all attained even
under the guard 3|a, 3 not dividing b.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/_index|complete-block construction]] explains its role and remaining
arithmetic obligation. Definitions of the full normal-cut norm are in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/definitions|the common conventions]].

## How to verify

Read the proof and run the command on the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/_index|shared exact evidence page]]. Finite checks support the
construction and counterexamples; they do not replace the general proof.

## Roadmap

The denominator and strata are closed at author standing. Bounding the norm of selected directions still requires arithmetic input.
