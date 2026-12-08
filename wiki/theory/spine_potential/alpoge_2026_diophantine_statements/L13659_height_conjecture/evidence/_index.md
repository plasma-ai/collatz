---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/evidence
desc: |
  Structural checks for L13659 (HeightConjecture.lean): exact scaling
  invariance of DegreeBelow under omega |-> lambda omega, slope g/2 = g * (6/12)
  Szpiro compatibility, and Faltings vs Deligne normalization offset.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/evidence/main.py|main.py]]: Runnable checks for L13659.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Scaling invariance of `DegreeBelow`.** For $\lambda \in K^\times$ in
   $K = \mathbb{Q}$ and $K = \mathbb{Q}(\sqrt{5})$ (e.g. $\lambda = 3 + \sqrt{5}$,
   $N(\lambda) = 4$), verifies that scaling $I \mapsto \lambda^{-1} I$ and
   $\|\omega\|_{L^2, s}^2 \mapsto |s(\lambda)|^2 \|\omega\|_{L^2, s}^2$ leaves
   $-\bigl(\frac{\log N(I)}{d} + \frac{1}{d}\sum_s \frac{1}{2}\log \|\omega\|_{L^2, s}^2\bigr)$
   invariant to $10^{-12}$.
2. **Sharp slope $g/2$ compatibility with Szpiro.** Verifies that $g$ copies of
   a semistable elliptic curve with $h_F(E) \approx \frac{1}{12}\log |\Delta|$
   and Szpiro exponent $6$ give slope $g \cdot \frac{6}{12} = \frac{g}{2}$.
3. **Archimedean normalization shift.** Verifies that switching from Faltings'
   $(i/2)^g$ to Deligne's $(i/(2\pi))^g$ shifts $h_F(A)$ by the exact constant
   $\frac{g}{2}\log \pi$ (independent of $S$ and $\Delta_K$).

**What the run cannot show.** `L13659` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify height-definition invariance and slope consistency only; they do
not prove the Faltings Height Conjecture.
