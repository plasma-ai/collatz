---
name: theory/g0_cycles/L1145_canonical_window_transfer/evidence
desc: "Exact executable checks for L1145, with finite coverage and limitations."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1145_canonical_window_transfer/evidence

[[theory/g0_cycles/L1145_canonical_window_transfer/_index|..]]

[[theory/g0_cycles/L1145_canonical_window_transfer/evidence/main.py|main.py]]: ...

***

The entry point `main.py` checks the clauses and domain described on
the owning claim. It uses the repository Python environment and exact integer
or rational arithmetic; no network access or Lean build is required.

The checker compares cylinders with actual trajectories for N<=12 and recomputes all 2^25 starting integers for the seven retained (27,17) run counts, in bounded NumPy chunks. Full execution normally takes under a few minutes; --quick omits the large correlation computation and reports that omission.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1145_canonical_window_transfer/evidence/main.py
```

Default execution performs the full stated check. Any `--quick` reduction is
reported by the entry point. Disposable output is not a premise.
