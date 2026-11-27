---
name: research/g0_cycles/primitive_norm_selection/evidence
desc: Exact coefficient, original-order witness and signed-control checks for the scoped primitive-norm argument.
tags: []
sources: []
created: 2026-10-25T01:29:14Z
updated: 2026-10-25T01:29:14Z
---

# research/g0_cycles/primitive_norm_selection/evidence

[[research/g0_cycles/primitive_norm_selection/_index|..]]

[[research/g0_cycles/primitive_norm_selection/evidence/main.py|main.py]]: ...

***

The fixed input `assets/witnesses.json` retains two primitive rational words,
an original-order identity discovered by a bounded lattice search, a
cyclotomic quotient and seven literal control cycles. `main.py` checks those
inputs by exact arithmetic without replaying the discovery search. It also
checks the complete coefficient and coprime-total domains stated in the
owning argument. The universal proofs are on that page; finite verification
does not supply the open integer-only selector.

From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/primitive_norm_selection/evidence/main.py
```

The default is the full declared check, takes a few seconds, writes no
outputs and remains effective under `python -O`. Its dependencies are the
repository Python environment, python-flint and `tools.Checker`.
