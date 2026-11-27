---
name: theory/g0_cycles/L8691_repeated_group_fold
desc: "L8691: Seven repeat certificates and a compatible mixed transition extend the 4031-component padding language."
id: L8691
statement: >-
  Let H(X)=(4031X+911)/1536 and P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8). H has literal self-folds preserving the source odd length and exponent sum for 3 1^r and 3 1^r 2 (r>=0), 3 1^r 4 (r>=1), 3 2^r (r>=0), 3 0^(3n)1, 3 0^(3n+1)4, 3 0^(3n+3)4 (n>=0), and 3 1^r 2^s (r>=2,s>=1). Arbitrary cyclic concatenations therefore fold at H. For an odd number of actual R_B returns of one positive unit integer source of least odd period 2k and minimum at least five, these folds give a nontrivial positive ordinary integer unit target of least period at most k, where k=sum(a+4).
status: proved
tier: 0
depends_on: ["L8678"]
created: 2026-10-28T19:04:57Z
updated: 2026-10-28T19:16:36Z
---

# theory/g0_cycles/L8691_repeated_group_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8691_repeated_group_fold/_proof|_proof]]: Seven repeat certificates and a compatible mixed transition extend the 4031-component padding language.

***

The [argument](_proof.md) gives the exact scope.

**Dependency role.** [[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 supplies closed localized integrality and strict period descent]].

**Standing.** Author-recorded, tier 0. No independent review, keystone ruling or proof of L526 is claimed.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/evidence/_index|self-contained exact coefficient and source checks]].

## Roadmap

The stated construction is complete at author standing. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/_index|compatible supplier for every remaining actual integer source]] remains open.
