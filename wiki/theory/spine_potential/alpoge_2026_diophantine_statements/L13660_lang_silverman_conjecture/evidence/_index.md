---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/evidence
desc: |
  Structural checks for L13660 (LangSilvermanConjecture.lean): quadratic
  canonical height extraction killing linear terms, rank-2 Néron-Tate regulator
  determinant identity, and HeightGap T = 0 / lattice-count sanity checks.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/evidence/main.py|main.py]]: Runnable checks for L13660.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Quadratic canonical height extraction.** Verifies that
   $h(n P) / n^2 = (q n^2 + \ell n + O(1)) / n^2 \to q$ kills any asymmetric
   linear term $\ell n$ from a non-symmetric ample line bundle $\mathcal{L}$.
2. **Rank-2 Néron–Tate regulator determinant.** For a concrete positive-definite
   quadratic form $q(x, y) = 2 x^2 + x y + 3 y^2$, verifies that the
   polarization pairing $\langle P_i, P_j \rangle = \frac{1}{2}(q(P_i + P_j) - q(P_i) - q(P_j))$
   yields the exact Gram determinant $\det = 2 \cdot 3 - (1/2)^2 = 23/4 > 0$.
3. **`HeightGap` boundary and lattice-count checks.** Verifies that at $T = 0$,
   $B (\lfloor\sqrt{B T}\rfloor + 1)^r = B$, and that for a rank-2 lattice with
   minimum nonzero norm $\ge 1/B$ ($B = 4$), the exact lattice-ball count
   $\#\{(x, y) \in \mathbb{Z}^2 : \frac{1}{4}(x^2 + y^2) \le T\}$ lies strictly
   below $B (\lfloor\sqrt{B T}\rfloor + 1)^2$ for $T \in \{0, 1, 2, 5, 10\}$.

**What the run cannot show.** `L13660` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify canonical-height and regulator definitions only; they do not
prove the Lang–Silverman Conjecture.
