---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/evidence
desc: |
  Structural and small-instance checks for L13658 (FueterPolyaExplicit.lean):
  6-fold tower base values, 3-adic valuation obstruction preventing axis
  collisions, and small-grid injectivity of x^n + 3 y^n for odd n in {3, 5, 7}
  with even-exponent negative control.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/evidence/main.py|main.py]]: Runnable checks for L13658.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Tower iteration base values.** Checks `tower(4, 0) = 16` and
   `tower(5, 0) = 65536` (so `tower(6, 0) = 2^65536` and
   `tower(6, 421) > tower(6, 0)`).
2. **3-adic valuation obstruction on axes.** For any odd $n \ge 3$ and nonzero
   $x, y \in \mathbb{Q}$, $v_3(x^n) \equiv 0 \pmod n$ whereas
   $v_3(3 y^n) \equiv 1 \pmod n$, ruling out collisions between $(x, 0)$ and
   $(0, y)$.
3. **Small-grid rational injectivity for odd $n \in \{5, 7\}$ and negative controls.**
   Verifies zero collisions on the $23 \times 23$ rational grid ($|p| \le 4$,
   $1 \le q \le 4$) for $n = 5, 7$, plus negative controls that $n = 3$
   collides at $(-3, 2)$ vs $(-3/2, 1/2)$ (both $-3$) and even $n \in \{2, 4\}$
   collide via $(-1)^n = 1$.

**What the run cannot show.** `L13658` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify small-exponent instances and structural obstructions only; they
do not prove injectivity for $n \ge \operatorname{tower}(6, 421)$.
