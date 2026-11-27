---
name: theory/g1_tower/L3365_ordered_gap_metrics/evidence
desc: "Exact re-runnable author evidence for L3365, with full source and primitive payment."
tags: []
sources: []
created: 2026-10-27T18:11:24Z
updated: 2026-10-27T18:17:06Z
---

# theory/g1_tower/L3365_ordered_gap_metrics/evidence

[[theory/g1_tower/L3365_ordered_gap_metrics/_index|..]]

[[theory/g1_tower/L3365_ordered_gap_metrics/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3365_ordered_gap_metrics/evidence/main.py
```

gap_family.py checks 36 metric-family rows and 60 single-gap changes including bank 58; gap_changes.py checks 49 simultaneous changes and 678 maximal runs, including both controls.

Arithmetic is exact Python integers, fractions and python-flint rational
matrices in the repository environment. The implementation lives in
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/evidence/_index|the shared ordered-block evidence]];
it reuses L3356's complete coefficient-kernel helper and, for the
endpoint comparison, L3360's separate value-coset optimizer. Every
entry point resolves paths from its file and uses explicit Checker
obligations which remain active under Python -O. It accepts no reduced
quick mode. Expected runtime is seconds to a few minutes on an ordinary
development machine. Disposable exact records go only to the shared
evidence/output directory and are not premises.

These are deterministic finite author checks. The owning written
proof supplies the all-order deduction; numerical logs do not certify
that deduction. Displayed logarithms are not used to decide signs.
Negative witness margins do not assert global one-norm optimality.
No independent verification or whole-target solution is asserted.
