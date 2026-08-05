---
name: spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence
desc: Exact drivers for the full-entropy corridor — main.py (construction and pd-verification battery), full_shift_check.py (the w_FS companion's band, pd and depth-floor checks), deep_checks.py (independent hostile battery with rebuild-and-break mutations, pushed to deep plateaus), named_exclusion_driver.py (exact growth certificates for the integer-slice exclusion corollary) and full_entropy_tools.py (the shared exact-word library). No floating-point value decides a verdict.
tags: []
sources: []
created: 2026-07-31T10:45:00Z
updated: 2026-08-05T21:00:58Z
---

# spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence

[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/deep_checks.py|deep_checks.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/full_entropy_tools.py|full_entropy_tools.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/full_shift_check.py|full_shift_check.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/named_exclusion_driver.py|named_exclusion_driver.py]]: the integer-slice exclusion corollary's exact lower-bound driver (both named words, slow-depth mutation turning downward).

[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/named_exclusion_report.json|named_exclusion_report.json]]: ...

[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/verify/_index|verify/]]: Independent verification legs adopted from the corridor-packages
steward (lots 1-2, pin 009a3af4): disjoint exact rebuilds of w_FE
and w_FS (binary-search greedy counts, forward-future pd scans, the
tail inequality in integer-power form) and the exact counterexample
probe against the pinned float density gate. Named red inputs
--m-shift=1, --shallow, --candidate-count=630930.

***

Four drivers over one shared exact-word library. `main.py` builds
`w_FE` and runs the construction and pd-verification battery,
`full_shift_check.py` verifies the full-shift companion `w_FS` (band,
gap dominance, anchor descent, closed-form pd set, depth floor),
`deep_checks.py` is the independent hostile battery — appearance
stabilization and the entropy floor pushed to deeper plateaus, with
mutations that rebuild the construction one broken parameter at a
time — and `named_exclusion_driver.py` certifies the exact growth
bounds behind the integer-slice exclusion corollary. Every verdict is
decided in exact integer or rational arithmetic via
`full_entropy_tools.py`; no floating-point value decides a check.
