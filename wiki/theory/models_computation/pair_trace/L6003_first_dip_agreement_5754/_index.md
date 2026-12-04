---
name: theory/models_computation/pair_trace/L6003_first_dip_agreement_5754
desc: "Every positive start above one descends at its first coefficient dip if that dip occurs by step 5754."
tags: []
sources: []
id: L6003
statement: |
  For shortcut T, let tau_m=min{t>=1:T^t(m)<m} and
   chi(m)=min{t>=1:3^A_t(m)<2^t}, with infinity allowed.
   For every positive integer m>1, chi(m)<=5754 implies tau_m=chi(m).
   For the maximal first-dip envelope of L6002, M(259)=4862 and
   M(5754)=841477. No bound on chi(m) for arbitrary m is asserted.
status: proved
tier: 0
depends_on: [L6002]
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/models_computation/pair_trace/L6003_first_dip_agreement_5754

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_proof|_proof]]: Proof of L6003: Every positive start above one descends at its first coefficient dip if that dip occurs by step 5754.

[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/evidence/_index|evidence/]]: An exact carry envelope and the complete seed interval certify first-dip agreement through 5754.

***

**Dependency role.** [[theory/models_computation/pair_trace/L6002_maximal_first_dip_carry/_index|L6002 reduces any failure to a finite interval of actual starts]].
The word horizon is not the size of the seed census. The evidence checks
seeds through 2^20 and an exact ceiling recurrence, not the word tree
through length 5754. The result applies to the 115/57 survivor-count
window and the 27/31, 47 and 251 tests without changing their weights.

## Verification

Author-recorded; no independent tier is asserted. Read [the complete argument](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/evidence/main.py`.

## Roadmap

The stated result is proved at author standing. [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|The survival-transport sketch]] states the remaining all-horizon obligations.

- [ ] Neither this page nor the proof credits Terras 1976. Section 2 of that
  paper concludes the same agreement, tau(n)=chi(n), through level 2592 from
  its threshold table and a machine tabulation.
  [[../library/terras_1976_stopping_time_problem/_index|The Terras 1976 source card records that conclusion and names this claim as proving it through level 5754 without citing the paper]].
  An attribution sentence here, saying that this range extends Terras's,
  would close this.
