---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/evidence
desc: |
  Structural and small-instance checks for L13649 (EffectiveMordellSharp.lean):
  SuperellipticCondition genus verification, fieldTerm(Q) = 1, 2g + n > 2
  degree floor delta >= 3, and S-unit curve X(X - 1)Y = 1 sanity checks.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/evidence/main.py|main.py]]: Runnable checks for L13649.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **`SuperellipticCondition N m` genus check.** Verifies that whenever
   $N \ge 2$ and $\exists a$ with $a(N - 1) \ge 3$ and $m \in \{aN, aN - 1\}$,
   the Riemann–Hurwitz genus $g = \frac{1}{2}((N - 1)(m - 1) - (\gcd(N, m) - 1))$
   satisfies $g \ge 2$, while noting $(N, m) = (3, 4)$ ($g = 3$) is outside the
   predicate.
2. **Degree floor for $2g + n > 2$.** Verifies that lines ($\delta = 1$:
   $g = 0, n = 1$) and irreducible conics ($\delta = 2$: $g = 0, n \in \{1, 2\}$)
   all have $2g + n \le 2$, while $G(X, Y) = X(X - 1)Y - 1$ ($\delta = 3$) has
   $g = 0, n = 3$ ($2g + n = 3 > 2$).
3. **`fieldTerm(Q) = 1` and $10\times$ exponent improvement over `L13648`.**
   Verifies $\operatorname{fieldTerm}(\mathbb{Q}) = 1$ and exact $10\times$
   reduction of `SmoothPlane` exponents ($2 \cdot 10^8$ vs $2 \cdot 10^9$ and
   $4 \cdot 10^{15}$ vs $4 \cdot 10^{16}$).

**What the run cannot show.** `L13649` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify predicate conditions and small instances only; they do not prove
Effective Mordell or Effective Siegel.
