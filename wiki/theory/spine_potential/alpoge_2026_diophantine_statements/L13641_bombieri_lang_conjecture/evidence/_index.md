---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/evidence
desc: |
  Structural checks for L13641: exact Bounded g P size-primitive checks on
  Fermat quartic X^4 + Y^4 - Z^4 = 0, genus formula (d-1)(d-2)/2 >= 2 for
  plane curves of general type, and log-canonical degree check on P^1 \ {0,1,inf}.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/evidence/main.py|main.py]]: Runnable structural and witness checks for L13641.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. `Bounded g P` size primitive (`deg P <= g` and `||P||_1 <= 2^g`) on the Fermat quartic `P(X, Y, Z) = X^4 + Y^4 - Z^4` (`deg = 4`, `||P||_1 = 3 <= 2^4 = 16`, genus `3 >= 2`).
2. General-type degree threshold for smooth hypersurfaces in `P^N`: `deg(K_X) = d - (N + 1) > 0` iff `d >= N + 2` (and for `P^1` with `s` boundary points, `deg(K_{P^1} + D) = s - 2 > 0` iff `s >= 3`).
3. Monotonicity of the `Bounded g` predicate in `g`.

**What the run cannot show.** `L13641` is a provisional statements-only import whose proof is unreleased; finite checks verify only the size primitives and canonical degree thresholds.
