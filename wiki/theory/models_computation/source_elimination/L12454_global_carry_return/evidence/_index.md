---
name: theory/models_computation/source_elimination/L12454_global_carry_return/evidence
title: "Evidence for L12454"
desc: "Checks 19340 exact potential edges, 6916 ballot word pairs, 21 fully priced ordinary escape members and their complete carry cycle, one exact 1600-letter packet prefix, and all four control cycles. Infinite scope follows from the four displayed slacks and the ordinary return proof."
tags: []
sources: []
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:56:15Z
---

# Evidence for L12454

[[theory/models_computation/source_elimination/L12454_global_carry_return/_index|..]]

[[theory/models_computation/source_elimination/L12454_global_carry_return/evidence/main.py|main.py]]: ...

***

The entry point uses exact integer and rational arithmetic and reads no cached output.
All required inputs are literal constants in main.py. Run its documented command from
the repository root; expected runtime is under a minute. No file is written.

Checks 19340 exact potential edges, 6916 ballot word pairs, 21 fully priced ordinary escape members and their complete carry cycle, one exact 1600-letter packet prefix, and all four control cycles. Infinite scope follows from the four displayed slacks and the ordinary return proof.

The written argument establishes the infinite scope; finite checks do not establish ordinary coverage.
