---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/evidence
desc: |
  Structural checks for L13642: exact off-boundary truncated counting function
  on P^1 \ {0, 1, inf}, verification of the relative-vs-absolute height scaling
  factor [F:Q], and Ackermann level ordering across WithForms/FromEquations.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/evidence/main.py|main.py]]: Runnable structural and instance checks for L13642.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Off-boundary truncated count `count(B, e, y)` for `P^1 \ {0, 1, inf}` (`B = X_0 * X_1 * (X_0 - X_1)`, `e = 3`) on primitive coprime integer points `y = (c, a)` (`a + b = c`): verifies exact equality `count(B, 3, y) = log(rad(a * b * c))`.
2. Quirk check: on the boundary `y = (1, 0)` where `B(y) = 0`, `|B(y)|_p = 0 < |y_0|_p^3 = 1` holds at every prime `p` (infinite support), confirming why `y not in D` must be checked.
3. Relative vs. absolute height scaling: `log H_F(y) = [F : Q] * h_abs(y)` matches across `WithForms` (normalized) and `FromEquations` (relative).

**What the run cannot show.** `L13642` is a provisional statements-only import whose proof is unreleased; finite checks verify only the boundary counting function, quirk condition, and height scaling.
