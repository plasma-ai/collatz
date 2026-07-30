---
name: memory
desc: |
  Node memory root: the audit ledger and the wall-estate working thread.
tags: []
sources: []
created: 2026-07-29T21:47:51Z
updated: 2026-07-30T04:42:01Z
---

# memory

[[audits|audits]]: The node's audit ledger: one entry per iteration from the attached
REVIEW seat, each with model stamp, timestamp, iteration label, central
claim, verdict, and the audited-state fingerprint.

[[mint_stage/_index|mint_stage/]]: Tracked staging of iterations 21.1-21.3's mint-grade artifacts
and their runnable checks, so the parent's mint decision can act on
in-tree files (scratch is git-excluded and machine-local). Markdown
bodies are verbatim copies of the scratch originals with a
frontmatter wrapper added; the .py drivers are byte-identical copies
(the one C driver ships fenced in scan_ext_c with its sha256 pinned,
the wiki page-name rule barring raw .c files).

[[terminal_handoff|terminal_handoff]]: The wind-down handoff of the wall-estate leaf (main.collatz.g2p.wall_estate):
mission outcomes against the completion requirements, roadblocks, coverage
honesty, verify debt, and every live thread pinned at its frontier. Filed at
REVIEW 21.3, the planned last full productive iteration.

[[wall_estate_thread|wall_estate_thread]]: The leaf's working state: what each iteration landed on the d2_d3
wall-estate docket, the margin_events door's current shape, and the
frontier the next PLAN poses from. Rewritten in place, newest state first.

***
