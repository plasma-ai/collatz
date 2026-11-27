---
name: theory/g0_cycles/L1144_balanced_phase_split_certificates/evidence
desc: "Exact executable checks for L1144, with finite coverage and limitations."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1144_balanced_phase_split_certificates/evidence

[[theory/g0_cycles/L1144_balanced_phase_split_certificates/_index|..]]

[[theory/g0_cycles/L1144_balanced_phase_split_certificates/evidence/main.py|main.py]]: ...

***

The entry point `main.py` checks the clauses and domain described on
the owning claim. It uses the repository Python environment and exact integer
or rational arithmetic; no network access or Lean build is required.

The checker regenerates the 56-term modular support, the coupled five-coefficient lift, and the literal positive, negative, multiplier-three and multiplier-five controls. Exact assets are small certificate data, not cached success. Runtime is normally seconds.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1144_balanced_phase_split_certificates/evidence/main.py
```

Default execution performs the full stated check. Any `--quick` reduction is
reported by the entry point. Disposable output is not a premise.
