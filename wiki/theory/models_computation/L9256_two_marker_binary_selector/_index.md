---
name: theory/models_computation/L9256_two_marker_binary_selector
title: "Useful relations for two-marker binary words"
desc: "An explicit polynomial-height signed selector survives a pair of marker flips at distinct phases."
tags: []
sources: []
id: "L9256"
statement: "Let m>=2, 1<=k<m, and a_0,...,a_(m-1) be binary. Form epsilon_0,...,epsilon_(3m) by repeating a and flipping only positions m and 2m+k. Put sigma=(1-2a_k)/(1-2a_0), Q(X)=1+sum_(r=0)^floor((m-1)/k) sigma^r X^(m-rk), and gamma(X)=(1-X^m)Q(X). Then gamma has degree 2m, l1 norm H=2 ceil(m/k), sum_i gamma_i epsilon_(i+j)=0 for 0<=j<m, and 106|gamma(243/128)|>H(243/128)^(-m)."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T18:13:52Z
updated: 2026-10-28T18:13:52Z
---

# Useful relations for two-marker binary words

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9256_two_marker_binary_selector/_proof|_proof]]: An explicit polynomial-height signed selector survives a pair of marker flips at distinct phases.

[[theory/models_computation/L9256_two_marker_binary_selector/evidence/_index|evidence/]]: Exact arithmetic checks and retained inputs for the stated claim.

***

Let m>=2, 1<=k<m, and a_0,...,a_(m-1) be binary. Form epsilon_0,...,epsilon_(3m) by repeating a and flipping only positions m and 2m+k. Put sigma=(1-2a_k)/(1-2a_0), Q(X)=1+sum_(r=0)^floor((m-1)/k) sigma^r X^(m-rk), and gamma(X)=(1-X^m)Q(X). Then gamma has degree 2m, l1 norm H=2 ceil(m/k), sum_i gamma_i epsilon_(i+j)=0 for 0<=j<m, and 106|gamma(243/128)|>H(243/128)^(-m).

**Standing.** Author-recorded proof, tier 0.
No independent review or formal verification is claimed.

Read [_proof.md](_proof.md) and run:

```sh
uv run --no-sync python wiki/theory/models_computation/L9256_two_marker_binary_selector/evidence/main.py
```

The [[research/cofactor_approximation/kernel_selection/_index|selection argument]]
explains the consequence for the open binary-block exclusion problem and its
remaining uniform gap.

## Roadmap

The stated finite or restricted claim is resolved at author scope. It does
not settle GE_bin, actual cofactor payment, or convergence of every positive
integer. Its proof and finite certificate remain independently unreviewed.
