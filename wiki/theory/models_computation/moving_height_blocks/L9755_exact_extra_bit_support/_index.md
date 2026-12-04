---
name: theory/models_computation/moving_height_blocks/L9755_exact_extra_bit_support
desc: |
  L9755: The carry support is graded by extra valuation bits; the one-extra-bit class has an exact all-height classification.
tags: []
sources: []
id: L9755
statement: |
  For a t-edge 3x+1 valuation word a_i=1+e_i, E_i=sum_(r<=i)e_r,
  E_0=0 and total extra bits b=sum e_i, its carry is
  C_t=sum_(i=0..t-1)3^(t-1-i)*2^(i+E_i). At fixed t>=1,b>=0 the
  support contains exactly binom(t+b-1,b) distinct carries. For b=1 these
  are c_i=3^t+2^i*3^(t-i)-2^(t+1), 1<=i<=t, strictly decreasing.
  Every actual first moving-height block with b=1 and source height h>=1
  is exactly one of: (i) t=h,a=h+1 with extra bit at i and source in its
  binade satisfying x+1=-2^i*3^(-i) mod 2^(h+2); (ii) h even,
  x=2^(h+1)-1,t=h+1,a=h+2, with the extra bit last.
  This is a classification and membership test, not a uniform descent bound.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:56:53Z
---

# theory/models_computation/moving_height_blocks/L9755_exact_extra_bit_support

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9755_exact_extra_bit_support/_proof|_proof]]: Proof of L9755, with its precise native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). No independent or formal verification is asserted.

[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the full native carry parser]].
The support is polynomial in t for fixed b. No polynomial enumeration is
claimed when b grows with height. Its strict gaps uniformly reject
[[theory/models_computation/moving_height_blocks/L9754_small_carry_prefix_counterplay/_index|the small-carry synthetic transfers]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence entry point]] checks the
finite obligations with exact arithmetic. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --construction-only`.
Finite examples do not establish the universal quantifiers by themselves.

## Roadmap

[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
