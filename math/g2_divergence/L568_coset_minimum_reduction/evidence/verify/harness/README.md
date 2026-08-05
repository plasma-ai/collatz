---
name: g2_divergence/L568_coset_minimum_reduction/evidence/verify/harness/README
title: L568 independent attack harness
desc: Rerun and negative-control recipe for the pool2 lot-4 identity-attack leg verify_l568.py kept in this directory.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-08-05T01:06:43Z
---

# L568 independent attack harness

This harness reproduces L568's elementary identity layer with primitives
structurally disjoint from the frozen author evidence.

The author walks the inverse-halving digit recurrence and samples seeded random
conductors. `verify_l568.py` instead performs ordinary binary long division of
`(D-b)/D`, complements and reverses the resulting period, and independently
walks each coset by forward doubling. It exhausts all units for small odd
conductors and checks selected S-unit ladder cosets. Python integers decide
every load-bearing comparison; the logarithmic floor uses shifts only.

Rerun (`<node>/` — the pool steward's session node home, scratch outside the
durable corpus):

```sh
<node>/tmp/venv/bin/python \
  math/g2_divergence/L568_coset_minimum_reduction/evidence/verify/harness/verify_l568.py \
  --max-d 255 --full
```

Negative control (corrupts one long-division digit and passes only if the
ordinary checks catch it):

```sh
<node>/tmp/venv/bin/python \
  math/g2_divergence/L568_coset_minimum_reduction/evidence/verify/harness/verify_l568.py \
  --max-d 255 --negative-control
```
