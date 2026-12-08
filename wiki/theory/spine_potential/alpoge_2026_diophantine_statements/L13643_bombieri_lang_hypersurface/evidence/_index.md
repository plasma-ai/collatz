---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/evidence
desc: |
  Structural checks for L13643: exact Nat.log 2 D + 2 > 1 + log D inequality
  across D >= 1, boundary behavior at D = 0, and OneHypersurface exponent
  structure.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/evidence/main.py|main.py]]: Runnable structural and constant checks for L13643.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact inequality `floor(log_2 D) + 2 > 1 + ln D` for `D = 1..500`, plus `Nat.log 2 0 + 2 = 2` (confirming clean boundary handling at `D = 0, 1`).
2. Exact comparison between `OneHypersurface` (`d * G(g+d)`) and `OneHypersurfaceOver` (`G(g+d)`) complexity exponents at `d = 1` (identical inner factor) and `d >= 2`.

**What the run cannot show.** `L13643` is a provisional statements-only import whose proof is unreleased; finite checks verify only the discriminant-log bound and complexity formula structure.
