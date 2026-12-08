---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/evidence
desc: |
  Structural checks for L13668: exact sizeRoot exponent identity
  6*(1+eps)/(1-5*eps) = 6 + 36/(n+1), Kodaira component counts, and exact
  Weierstrass invariants (c_4, c_6, Delta, conductor) for curves 11a1 and 37a1.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/evidence/main.py|main.py]]: Runnable structural and instance checks for L13668.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact `Fraction` identity for the `sizeRoot` exponent: at `eps = 1/(n+6)`, `1 - 5*eps = (n+1)/(n+6) > 0` and `12 * (1 + eps) / (2 * (1 - 5*eps)) = 6 + 36/(n+1)` for `n = 0..20`.
2. Exact Weierstrass invariants `(c_4, c_6, Delta)` and `c_4^3 - c_6^2 = 1728 * Delta` for globally minimal curves `11a1` (`y^2 + y = x^3 - x^2 - 10x - 20`, `Delta = -11^5`, `N = 11`, type `I_5`, Ogg `f + m = 1 + 5 = 5 + 1`) and `37a1` (`y^2 + y = x^3 - x`, `Delta = 37`, `N = 37`, type `I_1`).
3. Exact `KodairaSymbol` component count table (`max(n, 1), 1, 2, 3, n+5, 7, 8, 9`).

**What the run cannot show.** `L13668` is a provisional statements-only import whose proof is unreleased; finite checks verify only the exponent algebra and sample elliptic-curve invariants.
