---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/evidence
desc: |
  Structural and small-instance checks for L13652 (EffectiveShafarevich.lean):
  4-canonical degree bound 8g - 8 = 4(2g - 2) >= 8, conductorSize normalization
  quirk check for d = 1 vs d = 2, and genus-2 curve Y^2 = X^5 - X sanity check.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/evidence/main.py|main.py]]: Runnable checks for L13652.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Degree bound $8g - 8 = 4(2g - 2) \ge 8$.** Verifies exact identity with
   $\deg(4 K_C)$ and non-truncation for all $g \ge 2$.
2. **`conductorSize` normalization check.** Evaluates `conductorSize(F, S)` at
   $F = \mathbb{Q}$ ($d = 1, |\Delta| = 1$) and $F = \mathbb{Q}(\sqrt{5})$
   ($d = 2, |\Delta| = 5$), confirming $\operatorname{conductorSize} \ge 1$ and
   verifying the `MINOR QUIRK` that $\log |\Delta_F|$ is unnormalized by $d$.
3. **Concrete genus-$2$ model $Y^2 = X^5 - X$.** Checks total degree
   $5 \le 8 = 8 \cdot 2 - 8$, coefficient-height sum $h(1) + h(-1) + h(-1) = 0$,
   and discriminant $\Delta(X^5 - X) = -256 = -2^8$ (good reduction outside $\{2\}$).

**What the run cannot show.** `L13652` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify helper quantities and a small example only; they do not prove
the Effective Shafarevich Conjecture.
