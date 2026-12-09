---
name: research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/evidence
desc: Stdlib-only exact-arithmetic drivers for the W_dB Horn-B construction — candidate_check.py (the construction battery), probe_families.py (exact (H)-coordinate probes on W-star, the coded word and a plateau family), adversarial_check.py (refutation-first pd audit recomputed from raw suffix scores) and word_tools.py (the shared exact-word library; log2 3 by rigorous rational interval). Finite checks only — the asymptotic claims are carried by derivation.md.
tags: []
sources: []
created: 2026-07-31T07:12:25Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/evidence/adversarial_check.py|adversarial_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/evidence/candidate_check.py|candidate_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/evidence/probe_families.py|probe_families.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/evidence/word_tools.py|word_tools.py]]: ...

***

Three stdlib-only drivers and a shared exact-word library.
`candidate_check.py` runs the construction battery, `probe_families.py`
measures the exact (H) coordinates on W★, the coded word and a plateau
family, and `adversarial_check.py` is the refutation-first audit that
recomputes pd times from the raw word's suffix scores rather than
trusting the block criterion; every verdict against `log₂3` uses
`word_tools.py`'s rigorous rational interval. Each driver takes an
output directory and exits 0 when its finite checks pass — the
asymptotic claims are carried by `derivation.md`, not here.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
