---
name: theory/g0_cycles/L2946_binary_complementary_shadow_consumer
desc: "A binary source gives an integral positive shadow whose literal phase rounding removes every old two; full admission then forces strict primitive block rank."
tags: []
sources: []
id: L2946
statement: |
  Let e be a primitive mixed word over {1,2}, of length K and sum A,
  with D=2^A-3^K>0. Let b be a positive odd integer and x a positive
  odd integer cycle 3x_i+b=2^e_i x_(i+1). Put B_i=sum_(j<i)e_j,
  W_i=2^B_i, C_i=W_i x_i, b2=A-K, O=2K-A, E=2^b2-1 and
  Y the cyclic shift (Yv)_i=v_(i+1) for i<K-1 and
  (Yv)_(K-1)=2^A v_0. Define H=E(Y-2)^(-1)W and
  V=(4-Y)H. Then 2H,V and J_V=(Y-3)^(-1)bV are integral,
  V and J_V are positive, V_0=sum_(e_i=1)2^(B_i-i), and
  (YV)_i=2V_i+2EW_i*1[e_i=1]. Moreover J_V=EC-2bH.
  For every 1<=alpha<2, T_i=2^floor(log2(alpha V_i)) has positive
  integer cyclic exponents f of sum A, with f_i=1 at every e_i=2.
  There are at most K distinct such words. Every positive composition
  f of A with those fixed ones has at most O<b2 exits. If its cycle
  at forcing b is integral, its primitive lexicographic rank
  (sum f_primitive-length f_primitive, number of letters >1)
  is strictly below (b2,b2). Neither full target admission nor a
  smaller target minimum or maximum is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T14:49:34Z
---

# theory/g0_cycles/L2946_binary_complementary_shadow_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2946_binary_complementary_shadow_consumer/_proof|_proof]]: A positive geometric filter, the binary exit recurrence, and primitive reduction establish the complementary-shadow consumer.

***

**Standing.** Complete author proof, tier 0. The strict-rank consumer is conditional on full admission.

Read [_proof.md](_proof.md) for the complete author argument.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/_index|cyclic-filter route]] states how this result is
used, its finite tests, and the unresolved ordinary-source selection step.

**How to verify.** From the repository root run `uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/evidence/main.py`.
The entry point checks the declared finite inputs and controls. The general
statement is justified by the written algebra, not by the finite replay.

## Roadmap

The stated result is complete at author standing. Ordinary full-determinant
selection and coverage of arbitrary nonbinary least sources remain open.
