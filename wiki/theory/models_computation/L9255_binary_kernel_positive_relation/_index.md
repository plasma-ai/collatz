---
name: theory/models_computation/L9255_binary_kernel_positive_relation
title: "Nonnegative relations in every binary kernel"
desc: "An explicit binary word has a strictly positive row-space witness and no nonzero nonnegative kernel vector."
tags: []
sources: []
id: "L9255"
statement: "For every m>=2 and binary epsilon_0,...,epsilon_(3m), the matrix M[j-1,i]=epsilon_(i+j)-epsilon_i, 1<=j<m and 0<=i<=2m+1, admits a nonzero real vector gamma with M gamma=0 and gamma_i>=0 for all i."
status: "refuted"
tier: 0
depends_on: []
created: 2026-10-28T18:13:52Z
updated: 2026-10-28T18:13:52Z
---

# Nonnegative relations in every binary kernel

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9255_binary_kernel_positive_relation/_refutation|_refutation]]: An explicit binary word has a strictly positive row-space witness and no nonzero nonnegative kernel vector.

[[theory/models_computation/L9255_binary_kernel_positive_relation/evidence/_index|evidence/]]: Exact arithmetic checks and retained inputs for the stated claim.

***

For every m>=2 and binary epsilon_0,...,epsilon_(3m), the matrix M[j-1,i]=epsilon_(i+j)-epsilon_i, 1<=j<m and 0<=i<=2m+1, admits a nonzero real vector gamma with M gamma=0 and gamma_i>=0 for all i.

**Standing.** Author-recorded refutation, tier 0.
No independent review or formal verification is claimed.

Read [_refutation.md](_refutation.md) and run:

```sh
uv run --no-sync python wiki/theory/models_computation/L9255_binary_kernel_positive_relation/evidence/main.py
```

The [[research/cofactor_approximation/kernel_selection/_index|selection argument]]
explains the consequence for the open binary-block exclusion problem and its
remaining uniform gap.

## Roadmap

The stated finite or restricted claim is resolved at author scope. It does
not settle GE_bin, actual cofactor payment, or convergence of every positive
integer. Its proof and finite certificate remain independently unreviewed.
