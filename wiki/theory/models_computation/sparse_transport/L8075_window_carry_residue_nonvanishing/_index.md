---
name: theory/models_computation/sparse_transport/L8075_window_carry_residue_nonvanishing
title: "L8075: Boundary carries and native residues certify nonvanishing"
desc: "Boundary carries and native residues certify nonvanishing."
tags: []
sources: []
id: "L8075"
statement: "Let A=3^40, B=2^63, d=3^19, c0=8d+2^33, M=A-B, rho=A/B, q=B/A. Suppose positive integers y_i obey B y_(i+1)=A y_i+c0+d epsilon_i with epsilon_i in {0,1} for L steps, and set Y_i=M y_i+c0. Let w>=1 and D>=0 be integers and let integral c=(c_0,...,c_D) satisfy sum c_m epsilon_(m+j)=0 for 0<=j<w, put H=sum|c_m| and Z_t=sum c_m Y_(m+t), and suppose all indicated steps exist. Then B^w divides Z0. Either of two sufficient conditions makes Z0 nonzero: (a) M does not divide sum c_m, in which case B^w<=|Z0|<=H rho^D(Y0+d); (b) for some u>=1, with b_j=sum c_m epsilon_(m+w+j) and T_u=sum_(j<u)A^(u-1-j)B^j b_j, s=v2(T_u)<63u, in which case v2(Z0)=63w+s and 2^(63w+s)<=H rho^D(Y0+d). Condition (a) needs L>=D+w, and (b) needs L>=D+w+u. There is no fixed coefficient norm ceiling in either implication; existence of affordable detecting c is not asserted."
status: "proved"
tier: 0
depends_on: ["L8064"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:00:37Z
---

# L8075: Boundary carries and native residues certify nonvanishing

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8075_window_carry_residue_nonvanishing/_proof|_proof]]: Proof of boundary carries and native residues certify nonvanishing.

***

Let A=3^40, B=2^63, d=3^19, c0=8d+2^33, M=A-B, rho=A/B, q=B/A. Suppose positive integers y_i obey B y_(i+1)=A y_i+c0+d epsilon_i with epsilon_i in {0,1} for L steps, and set Y_i=M y_i+c0. Let w>=1 and D>=0 be integers and let integral c=(c_0,...,c_D) satisfy sum c_m epsilon_(m+j)=0 for 0<=j<w, put H=sum|c_m| and Z_t=sum c_m Y_(m+t), and suppose all indicated steps exist. Then B^w divides Z0. Either of two sufficient conditions makes Z0 nonzero: (a) M does not divide sum c_m, in which case B^w<=|Z0|<=H rho^D(Y0+d); (b) for some u>=1, with b_j=sum c_m epsilon_(m+w+j) and T_u=sum_(j<u)A^(u-1-j)B^j b_j, s=v2(T_u)<63u, in which case v2(Z0)=63w+s and 2^(63w+s)<=H rho^D(Y0+d). Condition (a) needs L>=D+w, and (b) needs L>=D+w+u. There is no fixed coefficient norm ceiling in either implication; existence of affordable detecting c is not asserted.

**Dependency roles.** L8064 supplies the native positive integer recurrence and original-source coordinates. [[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_index|L8064]]

## Standing and verification

The argument is complete at author-recorded tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) states the scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/_index|The exact window evidence checks the numerical certificates, unchanged originals and controls]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_selection|The window-selection sketch states the remaining quantitative supplier and full positive exit gap]]. No further obligation remains for this stated lemma.
