---
name: research/spine_potential/g1_tower_kill_l527/routes/separator_program/evidence
desc: |
  Exact-integer probe of the window-local normal form: NF1/NF2 and
  the L577(E) consistency checks over the certified shortcut orbits of
  seeds 3001-6000 (2,000 steps each), plus the exhaustive connector
  gadget check, zero exceptions; stdlib only, exit 0 = green.
tags: []
sources: []
created: 2026-07-31T15:26:17Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/routes/separator_program/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/separator_program/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/separator_program/evidence/window_normal_form_probe.py|window_normal_form_probe.py]]: ...

***

Single-driver directory for the route's window-local normal form.
`window_normal_form_probe.py` runs the NF1/NF2 checks and the L577(E)
consistency comparison over the certified shortcut orbits of the odd and
even seeds 3001–6000 (2,000 shortcut steps each, every orbit asserted to
reach 1 or 2), then checks the connector gadget exhaustively on every
tuple of length at most 5 with entries 0–5, asserting zero exceptions.
It writes its counts to `counts.tsv` beside itself. Standard library
only; every verdict is an assert, so exit 0 is green.

`window_normal_form_probe.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
