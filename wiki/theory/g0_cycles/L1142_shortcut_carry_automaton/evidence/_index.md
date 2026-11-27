---
name: theory/g0_cycles/L1142_shortcut_carry_automaton/evidence
desc: "Exact executable checks for L1142, with finite coverage and limitations."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1142_shortcut_carry_automaton/evidence

[[theory/g0_cycles/L1142_shortcut_carry_automaton/_index|..]]

[[theory/g0_cycles/L1142_shortcut_carry_automaton/evidence/main.py|main.py]]: ...

***

The entry point `main.py` checks the clauses and domain described on
the owning claim. It uses the repository Python environment and exact integer
or rational arithmetic; no network access or Lean build is required.

The checker covers every positive-conductor word with K>=1 and N<=12, checking every level through N+1. The universal statement rests on the displayed proof, not this finite domain. Runtime is normally seconds.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1142_shortcut_carry_automaton/evidence/main.py
```

Default execution performs the full stated check. Any `--quick` reduction is
reported by the entry point. Disposable output is not a premise.
