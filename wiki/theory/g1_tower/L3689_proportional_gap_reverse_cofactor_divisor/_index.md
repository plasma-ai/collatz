---
name: theory/g1_tower/L3689_proportional_gap_reverse_cofactor_divisor
desc: "The reverse contact cofactors have an all-order collision divisor with multiplicity; numerical height remains separate."
tags: []
sources: []
id: L3689
statement: "For the reverse contact construction with p>=q>=1,m>=p+q+2, strip row and column multiplier powers to obtain N_ij(x)=beta_(p+i+1-j)x^(ij), 0<=i<q,0<=j<=q. Every maximal minor is divisible in Q[x] by D_q(x)=product_(j=1..floor((q-1)/20))(x^(10j)-2^(13j))^(q-20j). The common x-order is binom(q,3) and the largest cofactor degree is q(q^2-1)/3. After these proved divisions the maximal degree is q(q-1)(q+4)/6-10 sum_j j(q-20j)=13q^3/80+O(q^2). For m=5q,p=q and q in {4,8,12,16,20,24,32,40,48,60}, exact modular certificates show no further rational-polynomial gcd. No lower bound on specialized ordinary height or asymptotic specialized gcd is asserted."
status: proved
tier: 0
depends_on:
- L3688
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:55:13Z
---

# theory/g1_tower/L3689_proportional_gap_reverse_cofactor_divisor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3689_proportional_gap_reverse_cofactor_divisor/_proof|_proof]]: The reverse contact cofactors have an all-order collision divisor with multiplicity; numerical height remains separate. Proof and scope.

***

**Standing.** Author-recorded, tier 0. No independent verification or fixed-tape exclusion is claimed.

[[theory/g1_tower/L3689_proportional_gap_reverse_cofactor_divisor/_proof|Proof, hypotheses and limitations]].

**Dependencies.** [[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_index|L3688]]. Their roles are identified in the proof.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|Exact finite evidence]] reconstructs the retained cases; it proves no cofinal height bound.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade|A source-sensitive height bound after specialization and complete output content remains open]]. Cubic formal degree alone is not a numerical-height obstruction.
