---
name: theory/g0_cycles/L717_one_defect_uck_exclusion/evidence
desc: |
  Entry point for the retained one-defect route battery: exact transfer
  identities, closure constants, bounded scans, and negative controls.
  These finite checks accompany the universal proof; they do not
  reverify the published small-minimum exclusion.
tags: []
sources: []
created: 2026-09-07T12:59:00Z
updated: 2026-09-07T12:59:53Z
---

# theory/g0_cycles/L717_one_defect_uck_exclusion/evidence

[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|..]]

[[theory/g0_cycles/L717_one_defect_uck_exclusion/evidence/main.py|main.py]]: ...

***

Run `python3 evidence/main.py` from the claim directory. This entry point
dispatches to the [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/_index|canonical route battery]],
where the exact inputs, checked domains, and runtime are documented. It
adds no mathematical check and preserves the battery's failure status.
The universal exclusion is established by the linked proof composition,
not by these finite computations.
