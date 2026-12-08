---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/evidence
desc: |
  Structural and small-instance checks for L13657 (FueterPolyaConjecture.lean):
  Cantor pairing polynomial bijectivity on triangles x + y <= 20, early
  constant-chain values and subtraction non-underflow, and small-grid
  injectivity of x^3 + 3 y^3.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/evidence/main.py|main.py]]: Runnable checks for L13657.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Cantor quadratic pairing polynomials.** Verifies that both
   $f_1(x, y) = \frac{1}{2}((x+y)^2 + 3x + y)$ and
   $f_2(x, y) = \frac{1}{2}((x+y)^2 + x + 3y)$ take integer values on
   $\mathbb{N}^2$ and biject $\{(x, y) \in \mathbb{N}^2 : x + y \le 20\}$ onto
   $\{0, 1, \dots, 230\}$.
2. **Early `termsConst` helper values.** Computes exact values of
   `primitiveElementConstant`, `normFormConstant`, `kappa1`, `blockSize`, and
   `kappa3`–`kappa9` at small arguments and verifies non-underflow of
   `kappa10`, `kappa18`, and `kappa19` subtractions.
3. **Small-grid rational injectivity of $x^5 + 3y^5$ and negative controls.**
   Verifies zero collisions on the $31 \times 31$ rational grid ($|p| \le 5$,
   $1 \le q \le 4$) for $n = 5$, and confirms negative controls for $n = 3$
   ($(-3)^3 + 3 \cdot 2^3 = (-3/2)^3 + 3 \cdot (1/2)^3 = -3$) and even exponent
   $n = 2$ ($(1, 1)$ and $(-1, 1)$ both map to $4$).

**What the run cannot show.** `L13657` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify the Cantor polynomials, helper formulas, and small grids only;
they do not prove the Fueter–Pólya conjecture or Friedman's problem.
