---
name: theory/g1_tower/L12060_finite_ladder_source_height
desc: "A finite arithmetic ladder of odd-run lengths forces an explicit lower bound on its starting integer, independently of every later run."
tags: []
sources: []
id: L12060
statement: |
  Let X be a positive ordinary integer with shortcut-T odd-run lengths r_l, removing one even letter after each run and allowing r_l=0. Suppose r_l=d+kappa*l for 0<=l<=m+2n+1, where d>=3, kappa>=1, n>=1, m>=0 are integers. Put a=log2(3), A0=d+kappa(m+n+1), C=A0+1, sigma_m=(m+1)d+kappa*m(m+1)/2, V=Cn+(m+n+1)+(m+n+2)d+kappa(m+n+1)(m+n+2)/2, and H_up=a(sigma_m+n*A0)+n. Then log2(X+1)>=V-H_up-1, regardless of the nonnegative later run lengths. If m=floor(3n/5), V-H_up>=(4kappa/125)n^2+(d/25)n+(32kappa/25+8/5)n+2d/5. This is a finite-piece starting-state bound, not a theorem that every H1 history contains such pieces. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:48:54Z
---

# theory/g1_tower/L12060_finite_ladder_source_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12060_finite_ladder_source_height/_proof|_proof]]: Author proof of a finite arithmetic ladder of odd-run lengths forces an explicit lower bound on its starting integer, independently of every later run.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/_index|The complete-word source-height sketch]] explains the role of this result.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/evidence/_index|The portable evidence]] checks its finite controls; the proof below is algebraic.

## Roadmap

The finite-piece inequality is closed at author standing. The occurrence and joining-height estimate needed on arbitrary H1 histories remains open.
