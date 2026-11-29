---
name: theory/g2_divergence/L4762_moving_centre_envelope
title: "Exact moving-centre valuation envelope"
desc: "The infinite orbit of the two-block fixed centre has a finite greedy evaluation on positive integers, an exact time penalty and a charged height inequality."
tags: []
sources: []
id: L4762
statement: |
  For f_d(x)=(3^d*x+2^d)/2^(d+1), d in {2,3}, and each finite word w,
  let c_w=f_w(-4), T_w=sum(d+1), and H_tau(z)=sup_w(v_3(z-c_w)-tau*T_w),
  where the empty word is included and tau>=0. For every ordinary integer z>=4
  this supremum is finite and attained. Put A=v_3(z+4), r=v_3(2z-1).
  If r<2 then H_tau(z)=A=r. If r=2 and u=4(2z-1)/9, then
  H_tau(z)=max(A,2-3tau+H_tau(u)). If r>=3 and u=8(2z-1)/27, then
  H_tau(z)=max(2,3-4tau+H_tau(u)). Put D={z>=4:v_2(z) in {2,3}};
  an accepted block has z,f_d(z) in D and d=v_2(z). Every such block obeys
  H_tau(f_d(z))>=H_tau(z)+d-tau*(d+1). An attaining greedy suffix w from u
  to z, of odd count O and time T, obeys H_tau(z)=O+v_3(u+4)-tau*T and
  H_tau(z)<=log_3(2z)+(log_3(2)-tau)*T. In particular H_0(z) equals the
  complete greedy past odd count plus v_3(2R-1) in {0,1} at its root R.
status: proved
tier: 0
lean: Collatz.L4762.claim
depends_on: []
created: 2026-10-27T17:35:00Z
updated: 2026-11-25T01:24:40Z
---

# Exact moving-centre valuation envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4762_moving_centre_envelope/_proof|_proof]]: The infinite orbit of the two-block fixed centre has a finite greedy evaluation on positive integers, an exact time penalty and a charged height inequality.

***

**Standing.** Author-recorded proof, tier 0; no independent review
or solution of L528 is asserted. The declaration named in the `lean:`
field, `Collatz.L4762.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded.

The [proof](_proof.md) gives the full argument and its scope.

## Roadmap

This statement is proved at its displayed scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/_index|root-potential sketch]] keeps the arbitrary-switch height
bound and unrestricted H2 extraction open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/evidence/_index|exact evidence]] checks the stated finite
instances and controls; it is not a substitute for the universal proof.
