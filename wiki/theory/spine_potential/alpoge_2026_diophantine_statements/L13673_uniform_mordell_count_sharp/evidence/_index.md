---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/evidence
desc: |
  Structural checks for L13673 (UniformMordellCountSharp.lean): regime-vacuity
  transition of Model vs Count on a lower-level Ackermann proxy, IsModel
  bidegree/height check on Y^2 - (X^5 - X), and dominance over L13672.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/evidence/main.py|main.py]]: Runnable checks for L13673.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Regime-vacuity transition (`MINOR QUIRK`) on Ackermann proxy.** Using
   $\operatorname{ack}(2, g + d + 5)$ vs $\operatorname{ack}(3, g + 5)$ at
   $g = 2$ (proxy for $\operatorname{ack}(11, g + d + 5)$ vs
   $\operatorname{ack}(18, g + 5)$), verifies that the upper count is strictly
   below the model threshold for small $d$ ($d = 1$: $19 < 1021$) and strictly
   exceeds it for sufficiently large $d$ ($d = 600$: $1217 > 1021$).
2. **Concrete `IsModel` bidegree and height.** For $P(X, Y) = Y^2 - (X^5 - X)$
   (genus $2$), checks $\deg_Y(P) = 2 > 0$, $\deg_X(P) = 5$, and
   $\operatorname{height}(P) = 0$.
3. **Strict dominance over `L13672`.** Confirms Ackermann level $11 < 33 \le 4(g + d) + 21$
   for all $g \ge 2, d \ge 1$.

**What the run cannot show.** `L13673` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify regime behavior and model predicates only; they do not prove
Uniform Mordell or Caporaso–Harris–Mazur strong uniformity.
