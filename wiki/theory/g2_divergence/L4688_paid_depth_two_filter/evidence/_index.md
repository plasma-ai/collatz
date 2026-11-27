---
name: theory/g2_divergence/L4688_paid_depth_two_filter/evidence
title: Exact paid-filter evidence
desc: Reconstruct fixed originals, full chart guards, complete depth certificates, mixed-bank excesses and bounded search domains.
tags: []
sources: []
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# Exact paid-filter evidence

[[theory/g2_divergence/L4688_paid_depth_two_filter/_index|..]]

[[theory/g2_divergence/L4688_paid_depth_two_filter/evidence/main.py|main.py]]: ...

***

The default entry point checks L4688--L4692 using exact integers and
fractions, explicit failure exceptions, and the shared Checker. It imports
the exact shortcut utilities of L4686 by repository-relative path. It
reconstructs every witness from its finite word; no cached output is an input
certificate. Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4688_paid_depth_two_filter/evidence/main.py
```

Expected runtime is under two minutes. There is no quick mode. The output
directory is disposable and ignored. The proof supplies the infinite
quantifiers; finite original replays do not establish divergence. The
bounded atlas and inverse searches remain incomplete at their stated scope.
The entry point also exposes an optional --searches mode to rerun the
longer inverse and ternary-splitting searches; that mode takes several
minutes and does not assert an impossibility theorem. All checks are
author evidence, not independent review.
