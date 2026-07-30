---
name: harness/r5_twin/README
title: R5 twin — exact \(3n-1\) carrier check
desc: ...
tags: []
sources: []
created: 2026-07-30T02:02:04Z
updated: 2026-07-30T02:02:04Z
---

# R5 twin — exact \(3n-1\) carrier check

From the worktree root:

```sh
python3 \
  .fractal/main.collatz.verify_garcia_tal/memory/harness/r5_twin/check.py \
  --sign -1 --max-n 300 --max-depth 12 --census-power 18 \
  | tee .fractal/main.collatz.verify_garcia_tal/memory/harness/r5_twin/output.txt
```

This uses exact integers and no third-party package; the clean-checkout command
does not depend on the ignored scratch venv (used with Python 3.13.12 to make
the frozen output). It checks the signed affine identity and finite
exceptional censuses for \(T_-(n)=(3n-1)/2\) on odd \(n\), and records the
all-depth symbolic reason the negative carry only strengthens the large-\(q\)
deduction. The boundary \(n=1\) is printed. The explicit failing input
`--sign 0` is rejected.

Expected last line:

```text
R5 TWIN VERDICT: the arithmetic sparsity theorem is sign-twin safe
```
