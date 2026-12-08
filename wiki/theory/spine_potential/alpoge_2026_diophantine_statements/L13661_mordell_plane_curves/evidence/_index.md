---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/evidence
desc: |
  Structural and small-instance checks for L13661 (MordellPlaneCurves.lean):
  equivalence of max(h(x), h(y)) <= B with L13648's coordinatewise bound,
  Klein quartic X^3 Y + Y^3 + X = 0 sanity check, and degree floor delta >= 4.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/evidence/main.py|main.py]]: Runnable checks for L13661.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **`max`-form equivalence with `L13648`.** Verifies
   $\max(a, b) \le B \iff (a \le B \wedge b \le B)$ and identical exponent
   constants ($2 \cdot 10^9$ and $4 \cdot 10^{16}$).
2. **Klein quartic $X^3 Y + Y^3 + X = 0$ ($\delta = 4, g = 3, \eta = 0$).**
   Verifies affine smoothness over $\mathbb{Q}$ (Jacobian $(3X^2 Y + 1, X^3 + 3 Y^2)$
   does not vanish at $(0, 0)$) and the rational point $(0, 0)$ with
   $\max(h(0), h(0)) = 0$.
3. **Degree floor $\delta \ge 4$.** Verifies $15 \delta [K:\mathbb{Q}] \ge 60$
   for all $\delta \ge 4$ and $[K:\mathbb{Q}] \ge 1$.

**What the run cannot show.** `L13661` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify curve-formulation equivalence and a small curve instance only;
they do not prove the Effective Mordell Conjecture.
