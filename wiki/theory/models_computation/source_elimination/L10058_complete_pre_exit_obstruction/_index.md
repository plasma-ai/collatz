---
name: theory/models_computation/source_elimination/L10058_complete_pre_exit_obstruction
desc: "Source 603 has no meeting with any smaller-rank positive original before its actual binary-language exit; its first possible payment is its rank drop at clock 14."
tags: []
sources: []
id: L10058
statement: "For the shortcut 3x+1 map and canonical rank rho, rho(603)=604. For every positive integer m with rho(m)<604, every integer q>=0 and every source clock 0<=t<=13, T^t(603) differs from T^q(m). The actual word of 603 is 11011101101101 through clock 14; its prefix in {1101110,1110110}^omega has length 12, while T^14(603)=2180 has rank 364. Thus a universal requirement to meet a lower-rank donor before the actual two-block-language exit is false, even with all positive heads and all independent donor clocks."
status: proved
tier: 0
depends_on: [L10050]
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T20:21:08Z
---

# theory/models_computation/source_elimination/L10058_complete_pre_exit_obstruction

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10058_complete_pre_exit_obstruction/_proof|_proof]]: Source 603 has no meeting with any smaller-rank positive original before its actual binary-language exit; its first possible payment is its rank drop at clock 14.

***

The [proof](_proof.md) reduces the quantified donor exclusion to exactly
400 odd heads and follows every one into its literal 1--2 cycle. It then
accounts for every even alias. The finite exclusion is author-recorded,
tier 0, and does not rely on an unproved termination assertion for an
unbounded donor set.

**Dependency role.**
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050 supplies the original-rank definition and payment criterion]].

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part exits`.
Its cap can only raise an error; a trajectory is accepted only upon literal
closure at the 1--2 cycle. This verifies all donor clocks, not a bounded
palette at a chosen common time.

## Roadmap

The pre-exit policy is refuted by the proved finite counterexample. The
source itself pays at clock 14. The
[[theory/models_computation/source_elimination/L10057_guarded_native_exit_payments/_index|original-priced exit families]]
show a surviving repair, whose general coverage remains open in the
[[research/models_computation/native_quotient/_index|whole-source sketch]].
