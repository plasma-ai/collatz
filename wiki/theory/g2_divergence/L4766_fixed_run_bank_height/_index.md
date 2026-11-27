---
name: theory/g2_divergence/L4766_fixed_run_bank_height
title: "Fixed-run full-bank height with one ordinary coefficient"
desc: "An ordered bank and finite exceptional-space induction charge the source core once; every fixed run class satisfies the relaxed envelope bound."
tags: []
sources: []
id: L4766
statement: |
  Put D={z>=4:v_2(z) in {2,3}} and f_d(z)=(3^d*z+2^d)/2^(d+1).
  For each fixed K>=1 and epsilon>0 there is a real C(K,epsilon) with
  the following property. Let w be any accepted literal word from one
  ordinary u in D to z in D, starting with three and having k<=K maximal
  three runs. Write u+4=4*3^m*h0 with h0 positive odd and 3 not dividing h0,
  T=sum(d+1), O=sum d, and ell twice the length of its final two run
  (zero if it ends with three). Set X=11*h0*3^(m+O-ell-2) and
  S=11*2^(T-2)*(z+4)/3^(ell+2). Then S is a positive integer and
  T<=v_2(S)<=log_2(h0)+epsilon*log_2(X)+C(K,epsilon).
  Consequently, for every fixed K there is C_K such that the envelope
  H_(3/5)(z) of L4762 is at most (7/10)log_2(z)+C_K whenever it has
  an attaining greedy word with at most K maximal three runs, including
  the empty word. No bound uniform in K is asserted.
status: proved
tier: 0
depends_on: ["L4762"]
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T19:19:58Z
---

# Fixed-run full-bank height with one ordinary coefficient

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4766_fixed_run_bank_height/_proof|_proof]]: The entire bank has opposite valuation orders; exceptional rational relations give finite contiguous merges or finitely many ordinary sources.

***

**Standing.** Author-recorded proof, tier 0. The classical Subspace
Theorem is an explicit imported premise; its proof is not reconstructed.
There is no independent whole-statement review or L528 solution claim.

The [proof](_proof.md) retains every bank term, coefficient and exception.
[[theory/g2_divergence/L4762_moving_centre_envelope/_index|L4762 supplies the attained greedy word and its exact seed contribution]].
[[../library/corvaja_zannier_2005_height_sunit_points/subspace_theorem|The precise classical Subspace-Theorem interface and read scope]]
explain the only external theorem used here.

## Roadmap and verification

[[theory/g2_divergence/L4769_uniform_run_cost/_index|The uniform run-cost input]] is open: a fixed-K constant
does not give a useful bound when K grows. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/_index|full argument sketch]] also retains unrestricted H2 coverage.
Read the proof and run the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/evidence/_index|exact local evidence]],
whose finite scope does not certify an ineffective constant or the source theorem.
