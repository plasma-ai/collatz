---
name: theory/g2_divergence/L957_odd_multiplier_circulation_lattice/evidence
desc: |
  Exact finite graph, carry, incidence and annihilator-rank controls for
  odd multipliers. The all-memory finite-index and surjectivity proofs
  are analytic, not extrapolated from this grid.
tags: []
sources: []
created: 2026-10-21T11:55:37Z
updated: 2026-10-21T11:55:37Z
---

# theory/g2_divergence/L957_odd_multiplier_circulation_lattice/evidence

[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_index|..]]

[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L957_odd_multiplier_circulation_lattice/evidence/main.py
```

The full and quick modes have the same finite scope. For `a=3,5,9,15`
and `K=1,...,5`, the driver checks both directions of connectivity,
every incidence projection and literal carry transition, the common
positive circulation, and the exact annihilator rank modulo the checked
prime 1000003. The modular rank gives a rational rank lower bound on
these finite matrices; the matching upper bound and the uniform theorem
are in the proof. Literal multiplication is also checked at all positive
inputs below 512, including a missing-flush negative control.

The driver uses the standard library and `tools`, writes no files, and
runs in a few seconds. Failures exit nonzero, including under `python -O`.
No solver or cached outcome is used. These are author controls, not an
independent proof or a finite reduction of the all-memory theorem.
