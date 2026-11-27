---
name: theory/g1_tower/L11804_complete_primitive_center_covers
desc: "Paid primitive-price bounds give complete finite center searches and exact two- and three-center minima."
tags: []
sources: []
id: L11804
statement: |
  Use the positive path, rational centers and W_star of L11803. Fix the selected cuts, B>=1 and an integer T>1. Writing P=prod_(b>=1)H(q_b) and h_tail=out(gcd(w_b*m_(p_b)+u_b : b>=1)), every W_star<T satisfies P<T, (M+1)H(q_0)P<T*h_tail and (M+1)H(q_0)<T(m_j+1). Enumerating all reduced positive-shifted tail centers in the first bound and then every source center in the latter bounds is a finite exhaustive cover; it permits zero links and degeneracies and uses no independently imposed height cutoff. For B=1 with nonzero primitive residual Q and k=gcd(A_0,A_1), W_star=(M+1)H(q_0)H(q_1)out(Q)/out(k). The complete L3823 divisor/convergent grid, with the k and tau caps proved here, gives global minima 89208/1415, 4440/23, 63774720/12287, 2557440/863 and 75924/205 on the actual rows (M,m,N,S)=(7,23,11,8),(7,13,15,10),(7,11,20,13),(95,11,19,10),(1025,103,16,8), respectively. On the unchanged word starting at 27, all rational B=2 choices have global minima 16 at cuts (0,1,2), 128 at cuts (0,1,3), and 144 at cuts (0,2,3), attained by centers (0,0,-1/2),(0,0,-3/16),(-4/9,-2,-1), respectively. These minimizers have two nonzero residuals, no proper zero subsum and outside common divisor one. On the retained regular_ramp and shallow_burst words with cuts (0,1,2), every W_star is at least 64. These are finite claims and do not imply a cofinal supplier. [map: shortcut T finite complete words]
status: proved
tier: 0
depends_on: ["L11803", "L3823"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:23:55Z
---

# theory/g1_tower/L11804_complete_primitive_center_covers

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11804_complete_primitive_center_covers/_proof|_proof]]: Paid primitive-price bounds give complete finite center searches and exact two- and three-center minima.

***

The [complete proof](_proof.md) is author-recorded, tier 0. No independent
verification or solution of L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L11803_primitive_chain_full_content/_index|L11803 supplies the full-content relation, price and height bounds]]; [[theory/g1_tower/L3823_complete_rational_center_grid/_index|L3823 supplies the exact divisor grid and continuous alignment minimum]].

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/_index|The original-word sketch]] identifies the
remaining cofinal supplier and its relation to the fixed-dimensional
consumer. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/evidence/_index|The portable exact evidence]]
recomputes the finite domains and witnesses, with all prices paid.

## Roadmap

The stated result is closed at author standing. The actual-word cofinal
upper-price supplier and growing-dimension loss remain open.
