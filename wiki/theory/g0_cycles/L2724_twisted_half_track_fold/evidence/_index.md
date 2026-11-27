---
name: theory/g0_cycles/L2724_twisted_half_track_fold/evidence
desc: "Exact 16-letter seam counterexample with full U, missing ordinary S, and legal folded endpoints at every rotation."
tags: []
sources: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-28T16:25:57Z
---

# theory/g0_cycles/L2724_twisted_half_track_fold/evidence

[[theory/g0_cycles/L2724_twisted_half_track_fold/_index|..]]

[[theory/g0_cycles/L2724_twisted_half_track_fold/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2724_twisted_half_track_fold/evidence/main.py`.
The input `assets/word.json` is an exact retained rational full-U control.
The checker reconstructs the closed rational cycle and checks each rotation,
the source identities, and the named illegal wrap. It uses the standard
library, the repository Checker/parser, and the retained research model at
`wiki/research/g0_cycles/full_u_weighted_selection/evidence/util/model.py`.
It writes no files and takes under a second and 128 MiB. The finite check
does not prove the universal statement, whose proof is given in prose.
