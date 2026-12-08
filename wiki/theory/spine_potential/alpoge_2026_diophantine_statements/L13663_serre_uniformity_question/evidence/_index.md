---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/evidence
desc: |
  Structural and constant checks for L13663 (SerreUniformityQuestion.lean):
  Weierstrass invariant normalization g_2 = c_4/12, g_3 = c_6/216 on concrete
  elliptic curves, hierarchy of the four explicit prime bounds, and
  SL_2(F_p) / GL_2(F_p) cardinality checks.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/evidence/main.py|main.py]]: Runnable checks for L13663.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Weierstrass invariant normalization.** For the minimal non-CM curve 11a1
   ($Y^2 + Y = X^3 - X^2$, $a_1 = 0, a_2 = -1, a_3 = 1, a_4 = 0, a_6 = 0$) and
   $Y^2 = X^3 - X + 1$, computes $b_2, b_4, b_6, b_8, c_4, c_6, \Delta$ and
   verifies exact equality $g_2^3 - 27 g_3^2 = \Delta$ with $g_2 = c_4/12$ and
   $g_3 = c_6/216$, plus $j \notin \{0, 1728\}$.
2. **Prime-threshold hierarchy.** Verifies that for every $d \ge 1$,
   $360 d^2 + 13 \ge 373 > 20$ (so `LargeImageAbove (2^2^2^20)` strictly
   implies `StrongUniformity`), and over $\mathbb{Q}$ ($d = 1$)
   $161 < 2^{20}$ (so `SerreUniformityRatAbove (2^2^161)` is strictly sharper
   than `LargeImageAbove`).
3. **Finite-field linear group orders.** Enumerates $\operatorname{SL}_2(\mathbb{F}_p)$
   and $\operatorname{GL}_2(\mathbb{F}_p)$ directly for $p \in \{2, 3, 5\}$ and
   verifies $|\operatorname{SL}_2(\mathbb{F}_p)| = p(p^2 - 1)$ and
   $|\operatorname{GL}_2(\mathbb{F}_p)| = (p - 1) p (p^2 - 1)$.

**What the run cannot show.** `L13663` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify normalization identities and bound comparisons only; they do not
prove Serre's uniformity question.
