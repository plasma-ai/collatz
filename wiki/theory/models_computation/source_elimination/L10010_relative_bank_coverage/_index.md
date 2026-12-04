---
name: theory/models_computation/source_elimination/L10010_relative_bank_coverage
desc: "A finite bank of originally affordable native donors yields recurrent one-sided and subcritical growth-rate payment consumers; the required upper bounds remain open."
tags: []
sources: []
id: "L10010"
statement: "Let A>=3 and N>=3 be integers and R>2^(N-1). Let rho(x)=(y+1)*(2/3)^v3(y+1), where y is the odd part of a positive integer x, and assume H(R): every positive integer with rho<R reaches 1. For x_0=3^A-10 freeze all donors z_(B,0)=3^B-1, 1<=B<N-1. Let o_t and o_(B,t) count the odd letters in the first t native source and donor steps, respectively. At clock t put e_B=B-A+o_(B,t)-o_t, u_B=3^max(-e_B,0), v_B=3^max(e_B,0), c_B=u_B*z_(B,t)-v_B*x_t, F_B=(2u_B-c_B)/v_B and H_B=max(u_B,v_B,|c_B|,1). Payment means a literal donor merger or a native source value of rank below R. If, on a trajectory assumed unpaid forever, min_B F_B<R-1 at arbitrarily late times, payment is forced. In particular min_B H_B<=L at such times suffices when 3L+1<R. If also R>=34, then any bound min_B H_B<=K*3^(gamma*t) at arbitrarily late unpaid times, with finite K>0 and gamma<1/8, forces payment."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# theory/models_computation/source_elimination/L10010_relative_bank_coverage

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10010_relative_bank_coverage/_proof|_proof]]: A finite bank of originally affordable native donors yields recurrent one-sided and subcritical growth-rate payment consumers; the required upper bounds remain open.

***

Let A>=3 and N>=3 be integers and R>2^(N-1). Let rho(x)=(y+1)*(2/3)^v3(y+1), where y is the odd part of a positive integer x, and assume H(R): every positive integer with rho<R reaches 1. For x_0=3^A-10 freeze all donors z_(B,0)=3^B-1, 1<=B<N-1. Let o_t and o_(B,t) count the odd letters in the first t native source and donor steps, respectively. At clock t put e_B=B-A+o_(B,t)-o_t, u_B=3^max(-e_B,0), v_B=3^max(e_B,0), c_B=u_B*z_(B,t)-v_B*x_t, F_B=(2u_B-c_B)/v_B and H_B=max(u_B,v_B,|c_B|,1). Payment means a literal donor merger or a native source value of rank below R. If, on a trajectory assumed unpaid forever, min_B F_B<R-1 at arbitrarily late times, payment is forced. In particular min_B H_B<=L at such times suffices when 3L+1<R. If also R>=34, then any bound min_B H_B<=K*3^(gamma*t) at arbitrarily late unpaid times, with finite K>0 and gamma<1/8, forces payment.

This conditional statement is proved directly from the native integer map. [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 gives one application chart]], but general entry into such a chart is not a premise supplied by this claim.

The [proof](_proof.md) is author-recorded, tier 0; it has not received independent adversarial verification.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|The continuation argument]] places this claim in the conditional fixed-original C sketch. [[research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/_index|Its common executable evidence]] checks the stated finite witnesses; it does not establish an open universal premise.

## Roadmap

- [x] Retain the exact scoped argument and its required witnesses.
- [ ] Obtain independent scrutiny before treating this as a settled premise of a candidate solution.
