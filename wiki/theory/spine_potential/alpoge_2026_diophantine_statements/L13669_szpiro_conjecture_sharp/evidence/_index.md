---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/evidence
desc: |
  Structural checks for L13669: exact h_Szp(W) = max(log|Delta|, log|c_4|^3)
  identity over Q confirming the Stage-1 redundancy quirk, Tamagawa bound
  scaling (2k)^(2^k) * Delta^(1/k), and sharp constant exponent checks.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/evidence/main.py|main.py]]: Runnable structural and instance checks for L13669.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Over `Q`, for globally minimal curves (`11a1`, `37a1`), verifies `h_Szp(W) = log|Delta| + log max(1, |c_4^3 / Delta|) = max(log|Delta|, log|c_4|^3) >= max(logMinDisc(W), h(j(W)))`.
2. Tamagawa factor inequality: for `p`-adic valuations `v >= 1` and `k >= 1`, `v <= (2k) * p^(v/k)` at small primes, illustrating the `(2k)^(2^k) * B^(12/k)` mechanism.
3. Exact `OverField` constant exponent check at `(d, m) = (1, 0)`: `((1+3)!)^160 * 42^2 = 24^160 * 1764` (tower height 2 vs `L13668`'s tower height 200).

**What the run cannot show.** `L13669` is a provisional statements-only import whose proof is unreleased; finite checks verify only the invariant identities, constant formulas, and sample curves.
