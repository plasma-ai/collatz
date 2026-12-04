---
name: theory/g2_divergence/L4586_binary_repetition_primitive_consumer
title: "Binary repetition with its complete primitive source price"
desc: "A repeated binary prefix gives a positive divisible integer and an odd-content original-source pullback, with no forced-repetition conclusion."
tags: []
sources: []
id: L4586
statement: |
  Put p=243, q=128, D=115 and F(qa+s)=pa+s for s in {0,1}.
  Let y0>=2 be an integer whose first L>=1 legal digits agree with
  u v^infinity, where |u|=m>=0 and |v|=r>=1. Define
  A(w)=D sum_(i<|w|) w_i q^i p^(|w|-1-i),
  B=p^m(p^r-q^r), A=(p^r-q^r)A(u)+q^m A(v), and reduce A/B=a/b.
  Then b is odd, 0<=a<=b, and q^L divides the positive integer
  by0-a, with q^L<=by0-a<=y0 p^(m+r).
  If also y0=107 mod115 and z0=(36y0-172)/115, set
  (A0,B0)=(115b,172b-36a) and g=gcd(A0,B0). Then g is odd,
  A0/g and B0/g are positive, their maximum is at most 172p^(m+r),
  and their nonzero evaluation at z0 is divisible by 2^(7L+2).
  This is a repetition consumer; no cofinal repetition supplier is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:48:20Z
---

# Binary repetition with its complete primitive source price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4586_binary_repetition_primitive_consumer/_proof|_proof]]: A repeated binary prefix gives a positive divisible integer and an odd-content original-source pullback, with no forced-repetition conclusion.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) has the exact stated scope.

The original-source premise includes the conductor class, as explained in
[[theory/g2_divergence/L4396_binary_center_source_identity/_index|the binary center identity]].
The proof is elementary from the displayed recurrence and pays the entire
primitive content. Finite lifts with changing y0 do not give a fixed-source
supplier.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/evidence/main.py
```

The finite checks and their arithmetic model are described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/_index|the evidence and scope account]].
They do not establish any missing all-support or fixed-source hypothesis.

## Roadmap

The displayed statement is proved at author standing; nothing in it is open. A supplier forcing cofinal repetition on one fixed integer remains open in the linked account.
