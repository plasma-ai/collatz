---
name: theory/g0_cycles/L12548_native_all_height_inverse_separation
desc: "Two complete native cycles have no off-source predecessor within the entire near-return window."
tags: []
sources: []
id: L12548
statement: |
  For the two explicit exponent words nonbinary_predecessor_word.json and
  quotient_large_control_word.json in the source_normalization evidence
  assets, let D=2^A-3^K, c=D/gcd(D,rho) and reconstruct all odd phases C
  of the positive S_c-cycle. They have (K,A)=(306,485) and (15601,24727),
  respectively, and gcd(D,rho)=1 in each case. Every canonical minimal
  inverse predecessor exceeds c. Among the complete odd inverse family
  P(y,k)=(2^(a(y)+2k)*y-c)/3, y in C, k>=0, only members already in C
  lie within strict distance 2c of any source phase. There are exactly
  1001 and 5610005 family members below max(C)+2c, respectively. In the
  smaller family 695 are off-source, each at distance greater than 231c
  from every source phase. Consequently each all-height, all-prefix
  near graph has only the original source cycle as a primitive recurrent
  cycle. The inputs are native c>1 cycles, not ordinary countercycles.
status: proved
tier: 0
depends_on: [L12547]
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# theory/g0_cycles/L12548_native_all_height_inverse_separation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12548_native_all_height_inverse_separation/_proof|_proof]]: Proof and exact scope of L12548.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or standing promotion is claimed.

The [_proof.md](_proof.md) contains the argument and exact scope. **Dependency role.** L12547 supplies the inverse-fibre identities and literal cycle correspondence; the native positivity and finite separation are checked here. The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/_index|source-normalization argument]] places it in the complete ordinary-cycle sketch.

**How to verify.** Read the proof and run the full exact replay:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/evidence/main.py
```

## Roadmap

The finite obstruction is complete at author standing. Ordinary source-conditioned selection remains open.
