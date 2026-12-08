---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/evidence
desc: |
  Structural checks for L13672 (UniformMordellCount.lean): jump operator
  identity on the successor function, monotonicity of jump, and minimum
  argument floor g + [F:Q] >= 3 (giving Ackermann level >= 33).
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/evidence/main.py|main.py]]: Runnable checks for L13672.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **`jump` operator on `succ(x) = x + 1`.** Verifies that
   `jump(succ, b) = succ^[succ^[99](b)](b) = 2b + 99` for all $b \in [0, 10]$
   and strictly exceeds `succ(b)`.
2. **Minimum argument floor.** For $g \ge 2$ and $[F:\mathbb{Q}] \ge 1$,
   $b = g + [F:\mathbb{Q}] \ge 3$, so the base Ackermann call
   `ack(4*b + 21, b + 5)` starts at level $4b + 21 \ge 33$ (strictly larger
   than `L13673`'s `ack(11, b + 5)`).

**What the run cannot show.** `L13672` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify the `jump` operator definition and argument floors only; they do
not prove the Uniform Mordell Conjecture.
