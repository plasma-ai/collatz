---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/evidence
desc: |
  Structural and small-instance checks for L13639 (ArtinHolomorphy.lean):
  S_3 2-dimensional irreducible representation Euler factors across all
  conjugacy classes, inertia-invariant restriction checks, and nonvanishing on
  Re(s) > 1.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/evidence/main.py|main.py]]: Runnable checks for L13639.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Irreducible $S_3$ representation and Euler factors.** Constructs the
   standard 2-dimensional irreducible representation $\rho : S_3 \to \mathrm{GL}_2(\mathbb{Z})$
   and verifies exact characteristic polynomials $\det(I - z \rho(\sigma))$ on
   each conjugacy class: $(1 - z)^2$ (order 1), $1 - z^2$ (order 2), and
   $1 + z + z^2$ (order 3).
2. **Ramified inertia-invariant subspaces.** Verifies $\dim V^{I_Q}$ for
   $I_Q = C_2$ (1-dimensional, factor $1 - z$) and $I_Q = C_3$ or $S_3$
   (0-dimensional, factor $1$), matching the `inertiaInvariants` definition.
3. **Artin factorization identity at local factors.** Checks that
   $(1 - z) \cdot (1 - \varepsilon(\sigma) z) \cdot \det(I - z \rho(\sigma))^2$
   equals the regular-representation local factor $(1 - z^{\operatorname{ord}(\sigma)})^{6 / \operatorname{ord}(\sigma)}$
   on every conjugacy class of $S_3$.
4. **Nonvanishing on $\operatorname{Re}(s) > 1$.** Verifies that $|P_v(N(v)^{-s})| > 0$
   for $N(v) \ge 2$ and $\operatorname{Re}(s) > 1$ since all eigenvalues are roots
   of unity.

**What the run cannot show.** `L13639` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify definition consistency and small instances only; they do not
prove Artin's holomorphy conjecture.
