---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/evidence
desc: |
  Structural checks for L13645 (DedekindConjecture.lean): exact Frobenius
  reciprocity and Grassmann multiplicity nonnegativity for Quotient and
  Compositum across all subgroup pairs of S_3 and D_4.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/evidence/main.py|main.py]]: Runnable checks for L13645.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Subgroup lattices of $S_3$ (6 subgroups) and $D_4$ (10 subgroups).**
   Enumerates all subgroups, intersections $H_1 \cap H_2$, and joins
   $\langle H_1, H_2 \rangle$.
2. **`Quotient` multiplicity nonnegativity.** For every chain $H \le K \le G$
   and every irreducible character $\chi$ of $G$, checks that
   $\langle \chi, 1_H \rangle_H - \langle \chi, 1_K \rangle_K \ge 0$ (and $= 0$
   for $\chi = 1$).
3. **`Compositum` Grassmann multiplicity nonnegativity.** For every pair
   $(H_1, H_2)$ of subgroups of $S_3$ (36 pairs) and $D_4$ (100 pairs) and
   every irreducible character $\chi$ of $G$, verifies
   $\dim \pi^{H_1 \cap H_2} + \dim \pi^{\langle H_1, H_2 \rangle} - \dim \pi^{H_1} - \dim \pi^{H_2} \ge 0$
   (with exact value $0$ on the trivial character $\chi = 1$, and strictly
   positive witness for two distinct order-2 subgroups of $S_3$).

**What the run cannot show.** `L13645` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify the representation-theoretic identities underlying `Quotient` and
`Compositum`; they do not prove Dedekind's conjecture.
