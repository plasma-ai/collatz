# L568 independent attack harness

This harness reproduces L568's elementary identity layer with primitives
structurally disjoint from the frozen author evidence.

The author walks the inverse-halving digit recurrence and samples seeded random
conductors. `verify_l568.py` instead performs ordinary binary long division of
`(D-b)/D`, complements and reverses the resulting period, and independently
walks each coset by forward doubling. It exhausts all units for small odd
conductors and checks selected S-unit ladder cosets. Python integers decide
every load-bearing comparison; the logarithmic floor uses shifts only.

Rerun:

```sh
.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l568/verify_l568.py \
  --max-d 255 --full
```

Negative control (corrupts one long-division digit and passes only if the
ordinary checks catch it):

```sh
.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l568/verify_l568.py \
  --max-d 255 --negative-control
```
