---
name: theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/evidence
desc: "Complete replay of 43 disjoint input cylinders and their six coalescing exits."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:26:05Z
---

# theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/evidence

[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/evidence/main.py
```

The retained `assets/residual_covers.json` contains the exact dyadic
partitions for S(3,215), S(2,40) and S(2,60). Each was constructed by
splitting the common integer input until a forced forbidden physical row
or a transition to one of the two held coalescence states. No producer
or discovery transcript is required to replay it.

The default check covers all 43 leaves: disjointness, total mass one,
each exact physical exponent, all 37 forced rejections, equal clocks,
the six target signatures and their affine low-coordinate maps. Checks
remain active under Python optimization. Arithmetic uses Python integers
and rational fractions, with `tools.Checker` and no external dependency.
Expected runtime is below one second. There are no output files.

The checker certifies the finite reductions. The proof separately composes
them with L2766 and L10108 and gives the unbounded sibling implication.
It does not check all the antecedent evidence, classify other signatures,
or establish independent verification standing.
