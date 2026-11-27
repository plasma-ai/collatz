---
name: theory/g0_cycles/L8688_maximal_order_matched_norm
desc: "L8688: At maximal Frobenius order every prime-power norm contribution is detected at the matched root."
id: L8688
statement: >-
  Let K be an odd prime, gcd(K,E)=1, D=2^E-3^K>0, and let a positive exponent word of length K and sum E contain a letter 1. Write C=sum_j 3^(K-1-j)2^S_j, rho^K=2, Phi=sum_j rho^(K S_j-E j), Omega=rho^t Phi normalized to an integral polynomial of degree at most K-1, and F=(rho-1)Omega. If p^a exactly divides D, p is not K, and ord_K(p)=K-1, then min(v_p(Norm(F)),a)=min(v_p(C),a).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:40:29Z
---

# theory/g0_cycles/L8688_maximal_order_matched_norm

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8688_maximal_order_matched_norm/_proof|_proof]]: At maximal Frobenius order every prime-power norm contribution is detected at the matched root.

***

The [proof](_proof.md) gives the full statement's argument.
**Standing.** Author-recorded, tier 0. No independent review or proof of L526 is asserted.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/_index|exact affine, classification and norm-factor evidence]].
It reconstructs its witnesses from retained inputs and uses explicit failure checks, including under Python optimization.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/shared_integer_values/closed_padding_folds/_index|whole-source and compatible-decoder suppliers]] remain separate open obligations.
