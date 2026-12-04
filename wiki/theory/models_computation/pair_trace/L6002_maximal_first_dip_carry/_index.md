---
name: theory/models_computation/pair_trace/L6002_maximal_first_dip_carry
desc: "An attained first-dip carry maximum bounds every ordinary start that survives its first coefficient dip."
tags: []
sources: []
id: L6002
statement: |
  For shortcut T and an odd count a>=0, let P_a=3^a,
   t_a=floor(log_2 P_a)+1 and beta_0=0. For a>=1 set
   beta_a=sum_(k=1)^a 2^floor(log_2(3^(k-1)))*3^(a-k), and
   V_a=floor(beta_a/(2^t_a-P_a)). Every parity word whose first
   coefficient dip has a odd inputs has length t_a and intercept
   B<=beta_a; equality is attained by such a word. If a positive integer
   m survives its actual first coefficient dip, then m<=V_a.
   Therefore, with M(H)=max({V_a:t_a<=H} union {0}), for every m>M(H)
   actual survival through each t<=H is equivalent to no coefficient
   dip through t. These are statements about the original integer m.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/models_computation/pair_trace/L6002_maximal_first_dip_carry

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6002_maximal_first_dip_carry/_proof|_proof]]: Proof of L6002: An attained first-dip carry maximum bounds every ordinary start that survives its first coefficient dip.

***

The envelope has the exact recurrence
`beta_a=3*beta_(a-1)+2^floor(log_2(3^(a-1)))`, computable by integer
bit lengths. It narrows possible surviving starts without treating a
nonempty real ceiling interval as an actual integer survivor. The
resulting finite-to-seed reduction is used by [[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003 to cover every positive start at a bounded coefficient horizon]].

## Verification

Author-recorded; no independent tier is asserted. Read [the complete argument](_proof.md).

## Roadmap

The stated result is proved at author standing. [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|The survival-transport sketch]] states the remaining all-horizon obligations.

- [ ] Neither this page nor the proof credits Terras 1976. The maximal
  first-dip intercept and the thresholds V_a and M(H) treat the same maximal
  remainder and threshold as that paper: its Theorem 2.6 (Mini-Max), and its
  Corollary 2.8 and Theorem 2.10, whose threshold m(k) has the form
  beta_a/(2^t_a-3^a) of V_a.
  [[../library/terras_1976_stopping_time_problem/_index|The Terras 1976 source card lists these statements as read on the print, with their proofs not audited]].
  An attribution sentence here that says what is re-derived would close this.
