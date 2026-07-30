---
name: harness/d1_reverse_lift/README
title: D1 — structurally disjoint reproduction
desc: ...
tags: []
sources: []
created: 2026-07-30T02:02:04Z
updated: 2026-07-30T02:02:04Z
---

# D1 — structurally disjoint reproduction

From the worktree root, rerun:

```sh
python3 \
  .fractal/main.collatz.verify_garcia_tal/memory/harness/d1_reverse_lift/check.py \
  --max-depth 12 --max-k 128 --max-x 512 \
  | tee .fractal/main.collatz.verify_garcia_tal/memory/harness/d1_reverse_lift/output.txt
```

This leg is structurally disjoint from frozen `audit.py` in both components:

- The author sweeps every residue \(n\bmod 2^N\) forward, builds an affine
  \((q,c)\) carrier along each trajectory, and inserts the resulting words
  into a set. D1 starts from parity prefixes and recursively lifts each prefix
  to its two candidate residue classes; it tests only the next parity by plain
  shortcut iteration. It never constructs or checks an affine carry.
- The author loops over all 4,227,072 triples \((k,x,y)\). D1 proves the
  residual bounds symbolically from
  \(\beta\leq k<2\beta\) and reproduces the family cardinality by
  \(512\sum_{k=1}^{128}k\), without enumerating a triple.

All pass/fail operations use Python integers and no third-party package. The
frozen output was generated under the scratch venv's Python 3.13.12, while the
command above remains runnable from committed bytes alone. The depth-zero empty-word
boundary is printed. The explicit failing input
`--branch-shift-multiplier 2` proposes two noncomplementary lifts and must
raise an `AssertionError`.

Expected last line:

```text
D1 VERDICT: author parity and translation counts reproduced disjointly
```
