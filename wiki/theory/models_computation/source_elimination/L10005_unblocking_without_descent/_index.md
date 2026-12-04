---
name: theory/models_computation/source_elimination/L10005_unblocking_without_descent
desc: "One fixed positive original clears its affine floor with no multiplicative or value descent, and remains without a formal meeting through 212 terminal letters."
tags: []
sources: []
id: "L10005"
statement: "For the L5511 original with j=645872314555289004315582301851257688997034712116302683913167179, put N=181549864782+188286357654*j, A=2N/3+2 and x0=3^A-10. Its first 212 native letters are OOOO(OOOOOEEE)^26 and its clock-212 point is odd. Its first floor crossing is b=204, yet mu_s=3^(o_s)/2^s>=1 and T^s(x0)>=x0 for every 0<=s<=204. Its initial (O^9E) shadow ends at v=10. With B=mu_v*(9-S_v)=176635/1024, one has min_(v<=s<=b)(mu_s/mu_v)>1/B. There is no equal native affine map with any companion 3^(A+d)-1 at any 0<=s<=212 and integer d."
status: "proved"
tier: 0
depends_on: ["L5511", "L10001"]
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10005_unblocking_without_descent

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10005_unblocking_without_descent/_proof|_proof]]: One fixed positive original clears its affine floor with no multiplicative or value descent, and remains without a formal meeting through 212 terminal letters.

[[theory/models_computation/source_elimination/L10005_unblocking_without_descent/evidence/_index|evidence/]]: One fixed positive original refutes mandatory descent and reciprocal-budget repayment.

***

For the L5511 original with j=645872314555289004315582301851257688997034712116302683913167179, put N=181549864782+188286357654*j, A=2N/3+2 and x0=3^A-10. Its first 212 native letters are OOOO(OOOOOEEE)^26 and its clock-212 point is odd. Its first floor crossing is b=204, yet mu_s=3^(o_s)/2^s>=1 and T^s(x0)>=x0 for every 0<=s<=204. Its initial (O^9E) shadow ends at v=10. With B=mu_v*(9-S_v)=176635/1024, one has min_(v<=s<=b)(mu_s/mu_v)>1/B. There is no equal native affine map with any companion 3^(A+d)-1 at any 0<=s<=212 and integer d.

This refutes two proposed necessary charges: that floor clearance
must undo the initial growth, and that its local multiplier must at
some time fall below the reciprocal of the residual E-sum budget.
It does not refute eventual payment: [[theory/models_computation/source_elimination/L10002_center_exit_mergers/_index|L10002 supplies the actual later merger at clock 766, offset 22]].

**Dependency roles.** [[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001 supplies the E-sum and multiplier identities]];
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the positive original and unchanged rank]].


Standing is author-recorded, tier 0. The [proof](_proof.md) and
[executable evidence](evidence/_index.md) have not received an independent
adversarial examination.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/_index|The changing-center sketch]] states
which conditional implication this supplies and which coverage gaps remain.

## Roadmap

- [x] State and prove the scoped result, with replayable author evidence.
- [ ] Obtain independent scrutiny before using this as a settled premise of a
  candidate solution.
