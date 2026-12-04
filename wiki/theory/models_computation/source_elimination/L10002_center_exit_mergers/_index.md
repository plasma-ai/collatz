---
name: theory/models_computation/source_elimination/L10002_center_exit_mergers
desc: "Eight fixed originals have guarded native mergers with positive integral donors below their unchanged original rank."
tags: []
sources: []
id: "L10002"
statement: "For each row (j0,v,b,t,d,tau) in the eight-original table on this page, put N=181549864782+188286357654*j and A=2N/3+2. For every integer j>=0 congruent to j0 modulo 2^(t-4), the L5511 original n with its unchanged rank R has terminal source x=3^A-10, first unblocking clock b and first positive formal-constant clock tau. At terminal clock t its native affine map equals that of 3^(A+d)-1, and no earlier terminal clock s admits an equal affine map for any integer offset d\u2032. Its positive integral donor h=2*3^(A+d-1)-1 has rank 2^(A+d)<R and T^(N+36+t)(n)=T^(1+t)(h). The initial shadow in the table ends at clock v."
status: "proved"
tier: 0
depends_on: ["L5511"]
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10002_center_exit_mergers

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10002_center_exit_mergers/_proof|_proof]]: Eight fixed originals have guarded native mergers with positive integral donors below their unchanged original rank.

[[theory/models_computation/source_elimination/L10002_center_exit_mergers/evidence/_index|evidence/]]: Exact replay of eight native original mergers and their infinite residue guards.

***

For each row (j0,v,b,t,d,tau) in the eight-original table on this page, put N=181549864782+188286357654*j and A=2N/3+2. For every integer j>=0 congruent to j0 modulo 2^(t-4), the L5511 original n with its unchanged rank R has terminal source x=3^A-10, first unblocking clock b and first positive formal-constant clock tau. At terminal clock t its native affine map equals that of 3^(A+d)-1, and no earlier terminal clock s admits an equal affine map for any integer offset d′. Its positive integral donor h=2*3^(A+d-1)-1 has rank 2^(A+d)<R and T^(N+36+t)(n)=T^(1+t)(h). The initial shadow in the table ends at clock v.

The table defines the finite constants in the statement. The first five
shadows are (O^kE) repeated, with k given by the label. The zero_tail shadow
has source -65/81 and word OOOO E repeated. The positive_tail shadow has
source -109/2187-10 and word OOOOEEEEOOEEEEO followed by E repeated.
The carry_counterexample shadow is (O^9E) repeated. In the last column,
tau is the first positive formal constant, not a payment criterion.

| label | j0 | v | b | t | d | tau |
| --- | --- | --- | --- | --- | --- | --- |
| k=4 | 7115950008221145003236641027805914942 | 128 | 286 | 1135 | 13 | 288 |
| k=5 | 12287551248450656094239262605305782493 | 130 | 331 | 341 | 41 | 335 |
| k=7 | 8480383749159100739733108698183432051 | 130 | 377 | 420 | 41 | 381 |
| k=11 | 21167181484786759828109389263392567275 | 131 | 334 | 341 | 37 | 338 |
| k=19 | 10041769787846620929710243684799510379 | 129 | 382 | 793 | 43 | 389 |
| zero_tail | 7657079295017846664376742246726323240 | 129 | 10 | 529 | -81 | 130 |
| positive_tail | 6951012347423292046441694706021895704 | 131 | 13 | 166 | -61 | 15 |
| carry_counterexample | 645872314555289004315582301851257688997034712116302683913167179 | 10 | 204 | 766 | 22 | 209 |

At every clock s the formal constant is defined by
2^s*T^s(3^A-10)=3^(A+o_s)+c_s, and unblocking means c_s>=-2^s.
An affine meeting here means equality of both the coefficient of Y=3^A
and the constant after the same number of terminal steps.

**Dependency roles.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the positive originals, terminal entry and fixed rank]].


Standing is author-recorded, tier 0. The [proof](_proof.md) and
[executable evidence](evidence/_index.md) have not received an independent
adversarial examination.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/_index|The changing-center sketch]] states
which conditional implication this supplies and which coverage gaps remain.

## Roadmap

- [x] State and prove the scoped result, with replayable author evidence.
- [ ] Obtain independent scrutiny before using this as a settled premise of a
  candidate solution.
