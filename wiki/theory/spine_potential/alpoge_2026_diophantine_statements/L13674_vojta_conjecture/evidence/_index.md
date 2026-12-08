---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/evidence
desc: |
  Structural checks for L13674: exact P^1 Weil-function sign check (h_K + h_D
  = h(P) for D = [0]+[1]+[inf]), P^(n-1) hyperplane-complement canonical sum
  deg(K + D) = 1, and weilTerm / tower parameter checks.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/evidence/main.py|main.py]]: Runnable structural and identity checks for L13674.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact divisor-degree identity on `P^(n-1)` with `D = sum_{i=0}^{n-1} {X_i = 0} + {sum X_i = 0}`: `deg(K) = -n`, `deg(D) = n + 1`, so `deg(K + D) = +1` (`K + D = H`) for all `n >= 2`.
2. On `P^1(Q)` (`n = 2`) with `P = [a : c]` (`a + b = c`, `gcd(a, b) = 1`), exact check that `h_K(P) + h_D(P) = -2 log c + 3 log c = log c = h(P)` and `N_empty^(1)(D, P) = log rad(a * b * c)` (recovering `abc`!).
3. Exact `weilTerm(S, eps, N)` positivity and monotonicity in `S`, `eps`, `N`.

**What the run cannot show.** `L13674` is a provisional statements-only import whose proof is unreleased; finite checks verify only the divisor-degree identities, `P^1` height/truncated-count match, and error-term formulas.
