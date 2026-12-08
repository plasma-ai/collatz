---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/evidence
desc: |
  Structural and small-instance checks for L13666 (SkolemPositivity.lean):
  forward-indexed listRecurrence agreement, torsionBound and skolemPeriod base
  values, order-0 edge case, and concrete positive vs oscillating simple LRS
  examples.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/evidence/main.py|main.py]]: Runnable checks for L13666.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Forward-indexed `listRecurrence` semantics.** Verifies that
   `recurrenceStep` + `listRecurrence` reproduces $u(m+k) = \sum_{i=0}^{k-1} a_i u(m+i)$
   on Fibonacci (`a = [1, 1]`, `init = [0, 1]`) and on a non-symmetric 3rd-order
   recurrence (`a = [2, -1, 3]`, `init = [1, 2, 5]`), confirming forward
   indexing (`a[0]` multiplies `u(m)`).
2. **`torsionBound` and `skolemPeriod` base values.** Checks
   `torsionBound(1) = 4`, `torsionBound(2) = 64`, `skolemPeriod(0) = 24`,
   `skolemPeriod(1) = 24`, and divisibility of `skolemPeriod(1)` by all orders
   of roots of unity in $\mathbb{Q}$ ($1, 2$).
3. **Order-$0$ edge case.** Checks `listRecurrence([], [], m) == 0` for all
   $m \in [0, 10]$.
4. **Simple LRS positive vs oscillating instances.** Verifies $u_m = 2^m + (-1)^m$
   (`a = [2, 1]`, `init = [2, 1]`) stays strictly positive and agrees in sign
   with its dominant part $2^m$ for all $m \ge 0$, whereas $u_m = (-2)^m + 1$
   (`a = [2, -1]`, `init = [2, -1]`) oscillates negatively on all odd $m$.

**What the run cannot show.** `L13666` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify recurrence conventions and small instances only; they do not
prove decidability of the Positivity Problem.
