---
name: theory/g0_cycles/L1147_two_adic_tail_identity/evidence
desc: "Exact executable checks for L1147, with finite coverage and limitations."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1147_two_adic_tail_identity/evidence

[[theory/g0_cycles/L1147_two_adic_tail_identity/_index|..]]

[[theory/g0_cycles/L1147_two_adic_tail_identity/evidence/main.py|main.py]]: ...

***

The entry point `main.py` checks the clauses and domain described on
the owning claim. It uses the repository Python environment and exact integer
or rational arithmetic; no network access or Lean build is required.

The checker covers all 8178 nonzero binary words through N=12, replaying each negative-integer branch sequence and the exact residue identity. Runtime is normally seconds.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1147_two_adic_tail_identity/evidence/main.py
```

Default execution performs the full stated check. Any `--quick` reduction is
reported by the entry point. Disposable output is not a premise.
