---
name: theory/models_computation/pair_trace/L7810_exponential_record_boundary
desc: "Open uniform bound for the exact exponentially weighted first-record boundary."
tags: []
sources: []
id: L7810
statement: |
  For the positive shortcut map and the exact finite record polynomials
  of L7809, J_z=P_z(1/2,1) satisfies J_z<=4/3 for every integer z>=3.
  Equivalently, use the recurrence
  J_z=2^(-z)+sum_(n<z,S(n)=z) kappa_n^2 J_n with full first-record
  affine guards. This assertion is open. It is sufficient for L529,
  but necessity from L529 and strict weakness relative to L529
  are not claimed.
status: open
depends_on: [L7809]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:03:58Z
---

# theory/models_computation/pair_trace/L7810_exponential_record_boundary

[[theory/models_computation/pair_trace/_index|..]]

***

This assertion is open. No verification tier is claimed.

The exact first test through 8192 has maximum \(2977/4096\) at 8.
It does not control the infinite range. A divergent fixed source would
make its one boundary term unbounded.
The large coefficients on arbitrary record paths cannot be bounded without
using the prescribed births \(2^{-y}\). Failure of this scalar majorant
would not by itself refute the finer record-clock Bellman demand.

**Dependency roles.** [[theory/models_computation/pair_trace/L7809_finite_record_forest/_index|L7809 defines the finite recurrence and proves the conditional no-divergence implication]].

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite inputs and source-tail enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish a global Bellman inequality or an
asymptotic no-divergence statement.

## Roadmap

Prove the source-preserving bound for the full recurrence, or produce an actual integer endpoint violating it. If it fails, retain the marked age coefficients and the full sibling supplier.
The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining no-divergence input]].
