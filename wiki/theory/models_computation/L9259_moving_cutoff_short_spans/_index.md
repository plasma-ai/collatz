---
name: theory/models_computation/L9259_moving_cutoff_short_spans
title: "Moving-cutoff short-span inclusion"
desc: "For every positive ordinary chain 3b_(j+1)=4b_j+epsilon_j with epsilon_j in {0,1,2}, every m>=2 and 2m+1<=d0<d1<=3m, let M_(m,d)[j,i]=epsilon_(i+j)-epsilon_i, T_d=3^m/((b_0+2)(4/3)^d+2), and S_d be the rational span of its integer kernel vectors of l1 norm strictly below T_d. Then zero padding maps S_d0 into S_d1."
tags: []
sources: []
id: "L9259"
statement: "For every positive ordinary chain 3b_(j+1)=4b_j+epsilon_j with epsilon_j in {0,1,2}, every m>=2 and 2m+1<=d0<d1<=3m, let M_(m,d)[j,i]=epsilon_(i+j)-epsilon_i, T_d=3^m/((b_0+2)(4/3)^d+2), and S_d be the rational span of its integer kernel vectors of l1 norm strictly below T_d. Then zero padding maps S_d0 into S_d1."
status: "refuted"
tier: 0
depends_on: []
created: 2026-10-28T19:35:00Z
updated: 2026-10-28T19:42:44Z
---

# Moving-cutoff short-span inclusion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9259_moving_cutoff_short_spans/_refutation|_refutation]]: A nonzero short span at width 41 becomes zero at width 60.

***

For every positive ordinary chain 3b_(j+1)=4b_j+epsilon_j with epsilon_j in {0,1,2}, every m>=2 and 2m+1<=d0<d1<=3m, let M_(m,d)[j,i]=epsilon_(i+j)-epsilon_i, T_d=3^m/((b_0+2)(4/3)^d+2), and S_d be the rational span of its integer kernel vectors of l1 norm strictly below T_d. Then zero padding maps S_d0 into S_d1.

**Standing.** Author-recorded refuted claim, tier 0. No independent review or formal verification is asserted.

Read [_refutation.md](_refutation.md). The [[research/cofactor_approximation/kernel_selection/width_repair/_index|width and separation argument]] explains the implication and its limits. Its exact finite evidence runs with:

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
