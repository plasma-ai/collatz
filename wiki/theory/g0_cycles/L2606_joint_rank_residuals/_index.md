---
name: theory/g0_cycles/L2606_joint_rank_residuals
desc: Adding full prefix residuals limits noncentral dependence to few jumps and central dependence to one total-residue budget.
tags: []
sources: []
id: L2606
statement: |
  Let distinct positive rational y_i with odd reduced numerators and
  denominators satisfy one cycle 2^e_i*y_(i+1)=m*y_i+c, with m>=3 odd,
  c an odd integer and e_i>=1. Let q be the common reduced denominator,
  L>=1 odd, sigma the actual increasing order, h0_sigma(j)=L+2j,
  a0=(y_sigma(0)-L)/2, aj=(y_sigma(j)-y_sigma(j-1))/2-1.
  Let A be the cyclic row matrix, Q the permutation from rank to cycle,
  C the cumulative-sum matrix, P=QC and B=AP. For gcd(q,6d)=1 define
  rho_s(x) as its least integer residue and L_s(x)=(x-rho_s(x))/s.
  The two vectors G_(p,d)=(B*L_(pd)(a), A*Q*L_(pd)(Ca)), p=2,3,
  are integral and each block has original forcing u=(c*1-A*h0)/2.
  Assume a>=rho_(6d)(a). If both G vectors are nonzero and
  G_(2,d)=lambda*G_(3,d), lambda!=3/2, put
  beta=2lambda/(2lambda-3), t=rho_3(L_d(a))-rho_2(L_d(a)).
  Then either beta>1 with t>=0 and sum(t)<=2, or beta<0 with at most
  one nonzero t_j, equal to -1, or t=0 and q=1. In every case
  q<=2*max(m,2^max(e_i)). The necessary normal forms N2, N1, N- and
  N0 in the proof hold. Central proportionality, including the common
  zero case, is equivalent to sum_j rho_(6d)(a_j)<2d. For integer a,
  at least one G vector vanishes if and only if sum(a)<3d. If m=3,c=1,L=3 and
  min(y)>1, noncentral dependence also implies min(y)<4K+8d+8;
  on that domain G_(2,1) and G_(3,1) are independent.
status: proved
tier: 0
depends_on: [L2602, L2603]
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:37:07Z
---

# theory/g0_cycles/L2606_joint_rank_residuals

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2606_joint_rank_residuals/_proof|_proof]]: Adding full prefix residuals limits noncentral dependence to few jumps and central dependence to one total-residue budget.

***

The [proof](_proof.md) gives the exact argument and its scope.

**Standing.** Complete author-recorded proof, tier 0. No independent
review, formal verification or weaker-keystone ruling is claimed.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/_index|Exact executable evidence]] checks the retained
identities and witnesses; its finite tests do not replace the symbolic argument.

## Roadmap

The exact dependence classification is proved at author standing. Its
noncentral bound still permits q=1, and its central budget still needs a
literal-unit supplier. The
[[theory/g0_cycles/L2607_cyclic_interval_loss_scale/_index|cyclic interval refinement]]
adds all rotated prefixes to control the remaining small-total form;
positivity propagation and zero-loss exclusion remain open.
