---
name: harness/b2_chernoff/README
title: B2 — exact Chernoff and exponent audit
desc: ...
tags: []
sources: []
created: 2026-07-30T02:02:04Z
updated: 2026-07-30T02:02:04Z
---

# B2 — exact Chernoff and exponent audit

From the worktree root, rerun the bounded sweep:

```sh
python3 \
  .fractal/main.collatz.verify_garcia_tal/memory/harness/b2_chernoff/check.py \
  --min-depth 29 --max-depth 200 \
  | tee .fractal/main.collatz.verify_garcia_tal/memory/harness/b2_chernoff/output.txt
```

The clean-checkout command uses only integers and `fractions.Fraction` and has
no third-party dependency. The frozen output was generated under the scratch
venv's Python 3.13.12. The script avoids
floating-point comparisons with \(e\): a rational moment-generating-function
bound with \(y=11/9\), plus certified rational Taylor bounds, proves the
dossier's \(\exp(-N/200)\) tail for every \(N\). The finite depth sweep checks
exact binomial tails by a root-free twentieth-power comparison. The analytic
certificate, not extrapolation from the sweep, supplies the all-depth result.

The empty-word boundary \(N=0\) is stated in the printout. The explicit
failing input `--threshold-num 10` is rejected because this checker is
specialized to the load-bearing displacement \(q-N/2\geq N/20\).

Expected last line:

```text
B2 VERDICT: all dossier Chernoff and exponent constants certified
```
