---
name: theory/g1_tower/L3691_proportional_gap_reciprocal_barrier
desc: "Constant-numerator reverse contact has only multiplier content and a negative rate outside an explicit logarithmic-degree exception."
tags: []
sources: []
id: L3691
statement: "For p=0,1<=q<=m in the reverse construction, let S_j=j(j+21)/2+10, D_m=alpha(m)-alpha(m-1), A(Z)=N/2^(qD_m), and P_m=a^S_m f_m. Then N is positive odd and coprime to odd a>=3, the complete coefficient gcd is gcd(a^S_m,N P_m-eta 2^(alpha(m)+qD_m)), and the exact primitive bank value is tau_m=alpha(m)+g_m. For prime a=3 or5 and q<m, put w=m-q-1,r=v_a(2^g_w-1). If q>r, the primitive leading coefficient is exactly N a^(S_w-r), so its actual value-minus-full-height is at most (13/20-log2(a)/2)m^2+O_a(m)<0 cofinally. The q=m recipe also has negative rate. At a=3 the uncovered q<=r is O(log m); a=3,m=53,q=3 refutes omission of that condition. No exclusion of the exceptional growing-degree regime or of the fixed tape is asserted."
status: proved
tier: 0
depends_on:
- L3688
- L3682
- L3686
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:55:13Z
---

# theory/g1_tower/L3691_proportional_gap_reciprocal_barrier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3691_proportional_gap_reciprocal_barrier/_proof|_proof]]: Constant-numerator reverse contact has only multiplier content and a negative rate outside an explicit logarithmic-degree exception. Proof and scope.

***

**Standing.** Author-recorded, tier 0. No independent verification or fixed-tape exclusion is claimed.

[[theory/g1_tower/L3691_proportional_gap_reciprocal_barrier/_proof|Proof, hypotheses and limitations]].

**Dependencies.** [[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_index|L3688]], [[theory/g1_tower/L3682_proportional_gap_real_slope/_index|L3682]], [[theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_index|L3686]]. Their roles are identified in the proof.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|Exact finite evidence]] reconstructs the retained cases; it proves no cofinal height bound.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade|The remaining reciprocal question is quadratic ternary cancellation on the exceptional sequence]]. Fixed-degree recipes retain the explicitly stated Subspace-Theorem premise of L3686.
