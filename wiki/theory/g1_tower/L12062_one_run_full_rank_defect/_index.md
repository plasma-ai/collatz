---
name: theory/g1_tower/L12062_one_run_full_rank_defect
desc: "Changing one run by one can change a normalized n-by-n Hankel matrix by rank n, even within a formal deep toll-one word."
tags: []
sources: []
id: L12062
statement: |
  Let n>=2 and d>=3 be integers. Set r_j=d+j, sigma_j=sum_(h<=j)r_h, q=3/2, v_(-1)=M and v_j=q^r_j v_(j-1)+2^(j-d). Change just r_L to r_L+1 at L=n-1, using the same M and recurrence, to get v'_j. For every positive real M, put E=(q-1)v_(L-1)/q^sigma_(L-1)>0. Then det((v'_(i+j)-v_(i+j))_(0<=i,j<n))=(-1)^(n(n-1)/2)(E q^sigma_L)^n!=0. Hence one changed run can give rank n, so no rank bound depending only on the number of changed runs holds for this whole-matrix perturbation. The formal run word still has r_j tending to infinity and 3r_(j+1)<5r_j+2. No common infinite positive-integer realizer or general height lower bound is asserted. [map: shortcut T normalized run arrays]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:48:54Z
---

# theory/g1_tower/L12062_one_run_full_rank_defect

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12062_one_run_full_rank_defect/_proof|_proof]]: Author proof of changing one run by one can change a normalized n-by-n Hankel matrix by rank n, even within a formal deep toll-one word.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/_index|The complete-word source-height sketch]] explains the role of this result.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/evidence/_index|The portable evidence]] checks its finite controls; the proof below is algebraic.

## Roadmap

The rank formula is closed at author standing. A different defect estimate, or a selection that pays for crossing or bypassing defects, remains possible.
