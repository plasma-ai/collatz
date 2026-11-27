---
name: theory/g0_cycles/L1143_decorated_denominator_family/evidence
desc: "Exact executable checks for L1143, with finite coverage and limitations."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1143_decorated_denominator_family/evidence

[[theory/g0_cycles/L1143_decorated_denominator_family/_index|..]]

[[theory/g0_cycles/L1143_decorated_denominator_family/evidence/main.py|main.py]]: ...

***

The entry point `main.py` checks the clauses and domain described on
the owning claim. It uses the repository Python environment and exact integer
or rational arithmetic; no network access or Lean build is required.

Exact checks cover all 820 permitted small base/decorating choices with 2<=a<=9 and (p,s) in {(2,3),(3,2),(3,4),(4,3)}, and the bases (5,3), (8,5), (65,41), (485,306) at (2,3). The infinite conclusions use the proof. Runtime is normally seconds.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1143_decorated_denominator_family/evidence/main.py
```

Default execution performs the full stated check. Any `--quick` reduction is
reported by the entry point. Disposable output is not a premise.
