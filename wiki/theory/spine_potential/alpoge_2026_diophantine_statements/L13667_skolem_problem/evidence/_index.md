---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/evidence
desc: |
  Structural and small-instance checks for L13667 (SkolemProblem.lean):
  dual reversed-vs-forward coefficient indexing verification, SML periodic zero
  set example, recSeqList padding/truncation check, and exact R(1, M)
  polynomial-in-(M+1) instantiation.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/evidence/main.py|main.py]]: Runnable checks for L13667.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Dual coefficient ordering check.** Implements both `recSeq` (reversed
   indexing) and `listRecurrence` (forward indexing). Verifies on
   `c = [3, -1, 2]` and `u0 = [1, 2, 5]` that `recSeq(c, u0)` differs from
   `listRecurrence(c, u0)` (demonstrating the `MINOR QUIRK` hazard) and equals
   `listRecurrence(list(reversed(c)), u0)` identically for $m \in [0, 14]$.
2. **Skolem–Mahler–Lech periodic zero set.** Checks $u_m = 1 + (-1)^m$
   (`c = [0, 1]`, `u0 = [2, 0]`): zeros are exactly $\{2j + 1 : j \ge 0\}$,
   periodic modulo $2 \mid 24 = \mathrm{skolemPeriod}(1)$.
3. **`recSeqList` padding/truncation and $N = 0$ edge case.** Verifies
   `recSeqList([], [], k) == 0` and zero-padding of short `u0`.
4. **Exact $R(1, M)$ polynomial-in-$(M+1)$ term of `skolemExplicit`.**
   Verifies $P(1) = 24$, $R(1, M) = 48 (M + 1)^{25}$, and `signsExplicit` inner
   argument $k! + H + 490$ at small $(k, H)$.

**What the run cannot show.** `L13667` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify indexing conventions and constant structure only; they do not
prove decidability of the Skolem Problem.
