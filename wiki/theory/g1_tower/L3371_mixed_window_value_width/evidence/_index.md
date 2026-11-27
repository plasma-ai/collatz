---
name: theory/g1_tower/L3371_mixed_window_value_width/evidence
desc: "Exact finite author checks for L3371, with full source, primitive payment and declared limits."
tags: []
sources: []
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T20:40:06Z
---

# theory/g1_tower/L3371_mixed_window_value_width/evidence

[[theory/g1_tower/L3371_mixed_window_value_width/_index|..]]

[[theory/g1_tower/L3371_mixed_window_value_width/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3371_mixed_window_value_width/evidence/main.py
```

This entry point runs the complete shared block-value check, whose
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/evidence/_index|evidence page specifies every input domain, arithmetic model and checked obligation]].
The written proof supplies the infinite statement. All retained checks use
exact integers and fractions and explicit Checker obligations, including
under Python -O; logarithms are display values only. No reduced quick
mode, external program, private path or cached success is used. Expected
runtime is seconds to a few minutes in the repository environment.
These are author checks, not independent verification.
