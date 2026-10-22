[cut]

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/main.py
```

The program uses exact integers, fractions and the shared Checker.
It checks 128 blocks for four fully specified choice sequences,
including the exact integer interpretation of the floor involving
log_2(3). A finite compatible cylinder seed checks the normalized
tail identity, its fixed denominator and exact local error at
selected prefixes. Sign and boundary mutations must be detected.

The complete default sample runs in a few seconds; `--quick` has
the same domain. Failure exits nonzero, including under `python -O`.
No cached result or floating-point estimate is used.

The infinite source theorem, irrationality for every choice
sequence, DIV* and TENDING are proved in the
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|argument]].
No finite compatible seed is itself evidence for those conclusions.

[cut]
