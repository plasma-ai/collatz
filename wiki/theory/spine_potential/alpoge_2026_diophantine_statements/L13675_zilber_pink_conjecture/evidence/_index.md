---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/evidence
desc: |
  Structural checks for L13675: exact sl_2 Lie-lattice Cartan positivity
  (ad(J)^3 = -ad(J), -(B * (1 + 2 ad(J)^2)) > 0, complex dimension 1) and
  exact MixedShimura.Datum realization of the pure algebraic torus G_m^d.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/evidence/main.py|main.py]]: Runnable structural and Lie-lattice checks for L13675.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Pure Shimura witness `sl_2(Z)` (`n = 3`, basis `h, e, f`) with `J_0 = (0, 1/2, -1/2)`: exact `Fraction` matrix check that `ad(J_0)^3 = -ad(J_0)`, `rank(ad(J_0)) = 2` (complex dimension `1`, upper half-plane `H`), and `-(B * (1 + 2 * ad(J_0)^2))` is symmetric positive definite.
2. Mixed Shimura realization of `G_m^d` (`d = 1, 2, 3`, `n = d + 1`, basis `w, e_1, ..., e_d` with `[w, e_i] = 2 e_i`): exact verification that `ad(w) * (ad(w) - I) * (ad(w) - 2*I) = 0`, `g_0 = Q*w`, `g_1 = 0`, `g_2 = Q^d`, and `complexDimension = d`.

**What the run cannot show.** `L13675` is a provisional statements-only import whose proof is unreleased; finite checks verify only the Lie-lattice axioms on `sl_2` and `G_m^d`.
