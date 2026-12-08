---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/evidence
desc: |
  Structural checks for L13637: exact radical and tower computations, classic
  high-quality abc triples (including Reyssat's triple), and small Collatz
  single-odd-run peak triples (1, 2^g w, 3^d m).
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/evidence/main.py|main.py]]: Runnable structural and instance checks for L13637.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Edge-case definitions `rad(0) = rad(1) = 1`, `rad(2^k 3^l) = 6`, and `tower` base cases.
2. Classic high-quality `abc` triples (`(1, 8, 9)`, `(3, 125, 128)`, `(2, 3^10 * 109, 23^5)` Reyssat), verifying `gcd(a, b) = 1`, `a + b = c`, and `quality = log(c) / log(rad(abc)) > 1`.
3. Collatz single-odd-run peak identity `1 + 2^g w = 3^d m` on small checkpoints, verifying coprimality and `rad(a*b*c) <= 6 * rad(m * w)`.

**What the run cannot show.** `L13637` is a provisional statements-only import whose proof is unreleased; finite checks verify only the definitions and sample triples, not the universal `abc` inequality.
