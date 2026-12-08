---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/evidence
desc: |
  Structural and small-instance checks for L13648 (EffectiveMordell.lean):
  smooth plane curve genus-degree floor delta >= 4, Fermat quartic X^4 + Y^4 = 1
  height check, and base 15 * delta * d >= 60 scaling check.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/evidence/main.py|main.py]]: Runnable checks for L13648.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Genus-degree floor $\delta \ge 4$.** Verifies that the arithmetic genus
   $(\delta - 1)(\delta - 2)/2$ of a plane curve of degree $\delta$ is at most
   $1$ for $\delta \in \{1, 2, 3\}$ and equals $3 \ge 2$ at $\delta = 4$,
   forcing $15 \delta d \ge 60 > 1$ for every genus $\ge 2$ plane curve.
2. **Fermat quartic $X^4 + Y^4 = 1$ ($\delta = 4, g = 3$).** Checks that the
   four affine rational points $(0, \pm 1), (\pm 1, 0)$ satisfy $G(x, y) = 0$
   with Weil height $h(x) = h(y) = 0$ and coefficient height $H = 0$, well
   within the bound.
3. **Logarithmic bound monotonicity.** Checks $\log((15 \delta d)^{4 \cdot 10^{16} d}) > \log((15 \delta d)^{2 \cdot 10^9 d}) > 0$
   for $\delta \ge 4, d \ge 1$.

**What the run cannot show.** `L13648` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify curve-genus floors and small instances only; they do not prove
the Effective Mordell Conjecture.
