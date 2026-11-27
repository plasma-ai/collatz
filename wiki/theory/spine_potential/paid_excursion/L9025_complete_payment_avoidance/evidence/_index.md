---
name: theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/evidence
desc: "Exact overlap probabilities, rational tail constants, native admissions and the retained finite matching code."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:46Z
---

# theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/evidence

[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_index|..]]

[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/evidence/main.py|main.py]]: ...

***

`main.py` checks overlapping-event probabilities by an exact binary
linear-system count and independently enumerated block choices. It
replays the 4096-bit code in
[[research/spine_potential/paid_excursion/evidence/assets/repetition_avoider.json|the retained repetition witness]],
checking all matching pairs, all repeated-period multiplier bounds,
prefix liveness, carries and native positive realization. The geometric
tail and decay constants are checked as rational inequalities.

The finite witness is separate from the infinite computable construction
in the [proof](../_proof.md). No cached result is an input. The checker
writes no files, uses integer arithmetic, and has identical coverage
with `--quick`. It takes several seconds and does not certify the
infinite theorem or ordinary-integer realization of an infinite code.
