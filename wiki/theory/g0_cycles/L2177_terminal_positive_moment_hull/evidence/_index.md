---
name: theory/g0_cycles/L2177_terminal_positive_moment_hull/evidence
desc: Exact four-round interval certificate and signed mass-nine repair for L2177.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:12:40Z
---

# theory/g0_cycles/L2177_terminal_positive_moment_hull/evidence

[[theory/g0_cycles/L2177_terminal_positive_moment_hull/_index|..]]

[[theory/g0_cycles/L2177_terminal_positive_moment_hull/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2177_terminal_positive_moment_hull/evidence/main.py`.
The entry point uses the shared
[[research/g0_cycles/shared_integer_values/moment_closure/evidence/_index|moment
certificate implementation and literal weight inputs]]. It checks the complete
four-round interval deletion, the forced source trajectory, every signed
weight moment and each balanced correction. Runtime is a few seconds, with
exact integer and rational arithmetic. No period cutoff is used. The proof's
complete horizontal sections supply the bridge to every real period.
