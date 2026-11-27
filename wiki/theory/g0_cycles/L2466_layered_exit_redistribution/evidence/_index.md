---
name: theory/g0_cycles/L2466_layered_exit_redistribution/evidence
desc: "Complete donor and bit selectors for the specified words, complete height-two joins, the compact repair, and every native exit redistribution."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:36:52Z
---

# theory/g0_cycles/L2466_layered_exit_redistribution/evidence

[[theory/g0_cycles/L2466_layered_exit_redistribution/_index|..]]

[[theory/g0_cycles/L2466_layered_exit_redistribution/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2466_layered_exit_redistribution/evidence/main.py
```

Complete donor and bit selectors for the specified words, complete height-two joins, the compact repair, and every native exit redistribution. Default and `--quick` have the same declared scope. All decisions
use exact integers or rational numbers; checks remain active under Python
optimization. Dependencies are the repository Python environment and its
shared `tools` harness; expected runtime is less than a minute, with a
one-GiB memory ceiling sufficient for these declared domains. The entry point exits nonzero on a failed obligation and
uses the shared `Checker` protocol. It regenerates reports under ignored
`evidence/output/`; cached success files are never premises.

This is author evidence for the [owning claim](../_index.md), not an
independent examination or a verification tier promotion. Infinite
conclusions use the analytic proof and the exact certificate meanings,
not extrapolation from a finite range.
