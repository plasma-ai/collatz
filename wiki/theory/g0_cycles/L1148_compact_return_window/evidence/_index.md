---
name: theory/g0_cycles/L1148_compact_return_window/evidence
desc: "Exact executable checks for L1148, with finite coverage and limitations."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1148_compact_return_window/evidence

[[theory/g0_cycles/L1148_compact_return_window/_index|..]]

[[theory/g0_cycles/L1148_compact_return_window/evidence/main.py|main.py]]: ...

***

The entry point `main.py` checks the clauses and domain described on
the owning claim. It uses the repository Python environment and exact integer
or rational arithmetic; no network access or Lean build is required.

The checker recomputes the retained height-window profiles, the literal 171-to-175 path, all sign and multiplier controls, and the decorated-family cutoff for four bases and r0 in {2,3,4,8}. A failed sufficient test at r0=2 is reported as inconclusive. Runtime is normally seconds.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1148_compact_return_window/evidence/main.py
```

Default execution performs the full stated check. Any `--quick` reduction is
reported by the entry point. Disposable output is not a premise.
