---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/evidence
desc: |
  Structural checks for L13671: Kummer-lift Fermat curve genus and residue-class
  counts for 2-variable {2, 3}-unit equations a x + b y = 1 (d = 4 -> genus 3,
  d^4 = 256 twists) and affine-puncture non-general-type sanity check.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/evidence/main.py|main.py]]: Runnable structural and witness checks for L13671.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Kummer lift of a 2-variable `{2, 3}`-unit equation `a * 2^e * 3^f + b * 2^g * 3^h = 1` at exponent `d = 4`: each of the `4^4 = 256` exponent residue classes yields a smooth plane quartic `alpha u^4 + beta v^4 = 1` of genus `(4 - 1)(4 - 2) / 2 = 3 >= 2` (general type, `N = 2`, `sigma = 4`).
2. Verification that `d = 3` gives genus `1` (elliptic, not general type), confirming `d >= 4` is the exact minimal Kummer exponent for 2-variable `S`-unit equations.

**What the run cannot show.** `L13671` is a provisional statements-only import whose proof is unreleased; finite checks verify only the Kummer-lift parameters and genus thresholds.
