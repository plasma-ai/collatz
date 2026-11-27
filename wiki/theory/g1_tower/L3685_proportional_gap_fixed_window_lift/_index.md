---
name: theory/g1_tower/L3685_proportional_gap_fixed_window_lift
desc: "At fixed depth parameter, the null lattice and integral source lifts have only linear logarithmic overhead."
tags: []
sources: []
id: L3685
statement: "Fix h>=2, odd a>=3 and eta=+/-1 in the degree-two source construction, and let m>=4h+4 tend to infinity. The actual zero-output input lattice has rank53 and contains 53 independent integer vectors of norm 2^O_(h,a)(m); its covering radius in its span has the same bound. For every prime p not dividing 2a the localized full output image is independent of m. At a=3,eta=1, set e=m(m+21)/2+10-2h(m+11)+h(2h+1), Lambda=3^-e I^B, where B requires 3^e|c0, and kappa=D nu with the unrounded real tail bound in the proof. Every nonzero P in Lambda has an actual integer B-input u with ||(2^t kappa u,c1(u))||/3^e <=2^O_h(m)||P||_1 for each fixed t. No cofinal bound on the output minima is asserted."
status: proved
tier: 0
depends_on:
- L3663
- L3664
- L3667
- L3669
- L3682
created: '2026-10-28T00:40:00Z'
updated: 2026-10-28T00:46:01Z
---

# theory/g1_tower/L3685_proportional_gap_fixed_window_lift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3685_proportional_gap_fixed_window_lift/_proof|_proof]]: At fixed depth parameter, the null lattice and integral source lifts have only linear logarithmic overhead. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The proof establishes the stated
interfaces or obstruction only. No independent verification or tape
exclusion is claimed.

[[theory/g1_tower/L3685_proportional_gap_fixed_window_lift/_proof|The proof records all hypotheses and the remaining limitations]].

**Dependencies.** [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663]], [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664]], [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667]], [[theory/g1_tower/L3669_proportional_gap_source_connection/_index|L3669]], [[theory/g1_tower/L3682_proportional_gap_real_slope/_index|L3682]]. The proof identifies their roles.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|Exact finite evidence]] supplements the mathematical argument; it proves no cofinal estimate.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/fixed_window|The remaining input is a cofinal second-minimum estimate]]. The lifting theorem removes representative cost at fixed h; it does not supply short outputs.
