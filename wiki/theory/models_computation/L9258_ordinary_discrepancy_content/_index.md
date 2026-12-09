---
name: theory/models_computation/L9258_ordinary_discrepancy_content
title: "Ordinary-source discrepancy and content"
desc: |
  For p = 243, q = 128, R = 115 and positive ordinary integers with q v_(j+1)
  = p v_j - 9 + epsilon_j (binary epsilon), b_j = R v_j - 9, w_j = b_j +
  epsilon_j: any integer polynomial f annihilating w with constant columns
  before first discrepancy a at j0 has q | a. If j0 >= m, L9257's primitive
  certificate g_0/D has norm >= q^(m-1)/2^nu (nu = v2(v_1 - v_0)), and q^r |
  (v_(i+1) - v_i) iff epsilon_i = ... = epsilon_(i+r). Assumes endpoints
  exist; asserts no infinite source.
tags: []
sources: []
id: "L9258"
statement: "Let p=243,q=128,R=115 and let positive ordinary integers satisfy q v_(j+1)=p v_j-9+epsilon_j with binary epsilon. Put b_j=Rv_j-9 and w_j=b_j+epsilon_j. For an integer polynomial f with sum f_i w_i=0 and constant weighted columns before their first discrepancy a at j0, q divides a. If j0>=m, the L9257 certificate g_0, divided by its positive coefficient content D, has norm at least q^(m-1)/2^nu, where nu=v2(v_1-v_0). For every available r>=0, q^r divides v_(i+1)-v_i exactly when epsilon_i,...,epsilon_(i+r) are equal. These assertions require the endpoints and digits used by the formulas to exist; they do not assert an infinite binary source exists."
status: "proved"
tier: 0
depends_on: ["L9257"]
created: 2026-10-28T19:35:00Z
updated: 2026-12-09T05:59:14Z
---

# Ordinary-source discrepancy and content

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9258_ordinary_discrepancy_content/_proof|_proof]]: Actual-source recurrence forces a large first discrepancy and a fixed-coordinate primitive cost.

***

Let p=243,q=128,R=115 and let positive ordinary integers satisfy q v_(j+1)=p v_j-9+epsilon_j with binary epsilon. Put b_j=Rv_j-9 and w_j=b_j+epsilon_j. For an integer polynomial f with sum f_i w_i=0 and constant weighted columns before their first discrepancy a at j0, q divides a. If j0>=m, the L9257 certificate g_0, divided by its positive coefficient content D, has norm at least q^(m-1)/2^nu, where nu=v2(v_1-v_0). For every available r>=0, q^r divides v_(i+1)-v_i exactly when epsilon_i,...,epsilon_(i+r) are equal. These assertions require the endpoints and digits used by the formulas to exist; they do not assert an infinite binary source exists.

**Standing.** Author-recorded proved claim, tier 0. No independent review or formal verification is asserted.

Read [_proof.md](_proof.md). The [[research/cofactor_approximation/kernel_selection/width_repair/_index|width and separation argument]] explains the implication and its limits. Its exact finite evidence runs with:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/width_repair/evidence/main.py
```

The checker covers the stated finite fixtures and construction identities;
the universal arguments are the mathematical proofs, not a conclusion of
finite enumeration.

## Roadmap

The stated claim is settled at author scope. Uniform useful selection,
GE_bin, and original-preserving capture remain open. Independent scrutiny
of the recorded argument remains outstanding.
