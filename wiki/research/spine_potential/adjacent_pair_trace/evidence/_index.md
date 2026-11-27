---
name: research/spine_potential/adjacent_pair_trace/evidence
desc: "Re-runnable bounded transition, signed-transfer, spatial-operator and odd-count-energy checks; no asymptotic inference."
tags: []
sources: []
created: 2026-10-24T12:19:46Z
updated: 2026-10-24T13:40:09Z
---

# research/spine_potential/adjacent_pair_trace/evidence

[[research/spine_potential/adjacent_pair_trace/_index|..]]

[[research/spine_potential/adjacent_pair_trace/evidence/main.py|main.py]]: ...

***

The parent page states the precise coverage and command. `main.py` runs the complete declared checks by default; `--quick` visibly omits the larger finite examples. All arithmetic deciding an obligation uses exact integers or rational numbers, with explicit overflow guards for array probes.

The spatial-operator checks compare the signed gradient formula with literal
composition and check every threshold crossing in the stated finite blocks
under 3x+1, 3x-1 and 5x+1. They also check actual forcing, dyadic block
cancellation and the centered two-step observable. The all-weight operator
obstruction and all infinite-time implications rely on the analytic proofs
in the parent research pages.
