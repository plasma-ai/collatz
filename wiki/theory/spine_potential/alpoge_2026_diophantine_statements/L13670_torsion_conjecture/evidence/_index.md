---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/evidence
desc: |
  Structural and small-instance checks for L13670 (TorsionConjecture.lean):
  Ackermann recursion small values, IsCM verification on roots of unity and
  quadratic fields (with non-CM cubic negative control), and g = 0 / d = 1
  boundary checks.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/evidence/main.py|main.py]]: Runnable checks for L13670.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Ackermann function recursion.** Verifies `ack(0, n) = n + 1`,
   `ack(1, n) = n + 2`, `ack(2, n) = 2n + 3`, `ack(3, n) = 2^(n + 3) - 3`, and
   `ack(4, 0) = 13`.
2. **`IsCM` on roots of unity.** Verifies that for every $n \in \{1, \dots, 12\}$
   and every primitive $n$-th root of unity $\zeta_n$, $y = \zeta_n^{-1}$
   satisfies $e(y) = \overline{e(\zeta_n)}$ simultaneously across all
   $\varphi(n)$ complex embeddings $e : \mathbb{Q}(\zeta_n) \hookrightarrow \mathbb{C}$.
3. **Negative control: non-CM cubic field $\mathbb{Q}(\sqrt[3]{2})$.** Checks
   that complex conjugation fixes the real embedding of $\sqrt[3]{2}$ while
   swapping the two non-real embeddings $\zeta_3 \sqrt[3]{2}$ and
   $\zeta_3^2 \sqrt[3]{2}$, so no single $y \in \mathbb{Q}(\sqrt[3]{2})$
   satisfies $e(y) = \overline{e(\sqrt[3]{2})}$ for all embeddings $e$.

**What the run cannot show.** `L13670` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify helper definitions and small instances only; they do not prove
the Uniform Torsion Conjecture.
