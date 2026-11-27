---
name: theory/g2_divergence/L11554_paid_two_reset_atlas
title: "A paid two-reset atlas with unrestricted loop lengths"
desc: "A fifteen-state ternary atlas connects even and odd resets with prime-to-six slope part five, allowing both loop lengths to vary without refreshing the original source."
tags: []
sources: []
id: L11554
statement: "Let h>=1 be an integer, n=5h-1 and m=2h-1. The synchronous pair (T^(t+1)m,T^t n) starts at the odd reset y+1=(5/3)(x+1), and J9(m)/J9(n)=2/5^9. If the same original pair follows the whole paired languages product_j[1^s_j 0010 0^r_j 11101010000] and product_j[1^s_j 0101 0^r_j 11000000101], with s_j,r_j>=0 and complete guards, then it stays in fifteen rational states, divergence transfers, and D(T^(t+1)m)<=max(9,D(T^t n)) at every t>=0. Every finite schedule has positive simultaneous ordinary realizers with h=2 mod3. No infinite ordinary realization or arbitrary-H2 acquisition is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:31:21Z
updated: 2026-10-29T13:31:21Z
---

# A paid two-reset atlas with unrestricted loop lengths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11554_paid_two_reset_atlas/_proof|_proof]]: Exact source and input words connect the even and odd resets, retaining one original source and its complete-depth comparison.

***

The [complete author argument](_proof.md) is recorded at tier 0. No independent review or whole-target proof is asserted. Its finite obligations are replayed by the [[research/g2_original_source_carry/reset_retention/evidence/_index|reset-retention evidence]].

The [[research/g2_original_source_carry/reset_retention/_index|whole-source sketch]] states the missing acquisition and same-source continuation inputs.

## How to verify

Read the complete proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/reset_retention/evidence/main.py
```

## Roadmap

Supply whole native retention under the complete minimum; finite realizability of every schedule is not one infinite positive original.
