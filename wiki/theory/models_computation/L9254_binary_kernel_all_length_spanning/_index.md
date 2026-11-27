---
name: theory/models_computation/L9254_binary_kernel_all_length_spanning
title: "All-length small spanning sets for binary kernels"
desc: "A periodic prefix with a terminal defect refutes the all-length exponential spanning bound."
tags: []
sources: []
id: "L9254"
statement: "For every integer m>=2 and binary word epsilon_0,...,epsilon_(3m), let M[j-1,i]=epsilon_(i+j)-epsilon_i for 1<=j<m and 0<=i<=2m+1. The rational kernel of M has a spanning set of integer vectors, each with l1 norm at most (128^3/243^2)^m."
status: "refuted"
tier: 0
depends_on: []
created: 2026-10-28T18:13:52Z
updated: 2026-10-28T18:13:52Z
---

# All-length small spanning sets for binary kernels

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9254_binary_kernel_all_length_spanning/_refutation|_refutation]]: A periodic prefix with a terminal defect refutes the all-length exponential spanning bound.

[[theory/models_computation/L9254_binary_kernel_all_length_spanning/evidence/_index|evidence/]]: Exact arithmetic checks and retained inputs for the stated claim.

***

For every integer m>=2 and binary word epsilon_0,...,epsilon_(3m), let M[j-1,i]=epsilon_(i+j)-epsilon_i for 1<=j<m and 0<=i<=2m+1. The rational kernel of M has a spanning set of integer vectors, each with l1 norm at most (128^3/243^2)^m.

**Standing.** Author-recorded refutation, tier 0.
No independent review or formal verification is claimed.

Read [_refutation.md](_refutation.md) and run:

```sh
uv run --no-sync python wiki/theory/models_computation/L9254_binary_kernel_all_length_spanning/evidence/main.py
```

The [[research/cofactor_approximation/kernel_selection/_index|selection argument]]
explains the consequence for the open binary-block exclusion problem and its
remaining uniform gap.

## Roadmap

The stated finite or restricted claim is resolved at author scope. It does
not settle GE_bin, actual cofactor payment, or convergence of every positive
integer. Its proof and finite certificate remain independently unreviewed.
