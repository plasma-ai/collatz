---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/evidence
desc: |
  Structural checks for L13664 (ShafarevichVarieties.lean): Jacobian smoothness
  IsSmoothForm in char p | d (Fermat cubic over F_3 vs F_5), binary cubic
  discriminant check (n = 2, d = 3), and cond(S) >= 1 check.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/evidence/main.py|main.py]]: Runnable checks for L13664.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **`IsSmoothForm` over $\mathbb{F}_5$ vs $\mathbb{F}_3$ ($\operatorname{char}(k) \mid d$).**
   Exhaustively evaluates $F(x_0, x_1, x_2) = x_0^3 + x_1^3 + x_2^3$ and its
   partial derivatives $(3 x_0^2, 3 x_1^2, 3 x_2^2)$ on all nonzero triples in
   $\mathbb{F}_5^3$ (smooth: zero common solutions) and $\mathbb{F}_3^3$
   (singular: $(1, 2, 0)$ satisfies $F = 0$ and $\nabla F = 0$, confirming
   good reduction outside $\{3\}$).
2. **Binary cubic form ($n = 2, d = 3$).** Checks $F(X, Y) = X^3 - Y^3$ has
   smooth reduction over $\mathbb{F}_5$ and $\mathbb{F}_7$ and singular
   reduction over $\mathbb{F}_3$ (matching discriminant $-27 = -3^3$).
3. **Conductor positivity.** Verifies $\operatorname{cond}(S) \ge 1$ for
   empty and nonempty $S$.

**What the run cannot show.** `L13664` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify smoothness-predicate semantics and small forms only; they do not
prove the Shafarevich conjecture for varieties.
