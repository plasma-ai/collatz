---
name: theory/models_computation/L11872_balanced_coin_native_factors
desc: "Balanced recoding yields near-maximal native source floors while avoiding both constant triples, and lowers the required finite-difference order by one."
tags: []
sources: []
id: L11872
statement: |
  Use the parameters and coin coefficients f_n of L11871 and replace
  each f_n=0 by 01 and each f_n=1 by 10 for 0<=n<L. The resulting
  length 2L word avoids 000 and 111. Put
  P_2=product_i(9^(2A_i)-8^(2A_i)) and
  C_2=8P_2/17+9^(2S-2). Then C_2 is an integer with 0<C_2<P_2,
  its complete native source cylinder is P_2 g+C_2=0 mod8^(2L),
  and every positive source obeys g>=(8^(2L)-C_2)/P_2. For
  p_bal=product_i(1+x+...+x^(2A_i-1)), the filter
  (x-1)^(s-1)p_bal has degree 2S-2 and constant output at
  m_bal+1 starts, m_bal=2L-2S+1: the output is p_bal(1)/2+1
  if s=1 and is 1 if s>=2. Alternating padding supplies, at every
  sufficiently large length k, a word avoiding both triples with
  log2(mu)>=3k-O_s(k^(s/(s+1))). No recurrence is asserted.
status: proved
tier: 0
depends_on: ['L11871']
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:21:53Z
---

# theory/models_computation/L11872_balanced_coin_native_factors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11872_balanced_coin_native_factors/_proof|_proof]]: Balanced recoding yields near-maximal native source floors while avoiding both constant triples, and lowers the required finite-difference order by one; proof.

***

**Standing.** Author-recorded proof, tier 0. No independent review,
native infinite-source exclusion or proof of Collatz boundedness is asserted.

Balanced recoding yields near-maximal native source floors while avoiding both constant triples, and lowers the required finite-difference order by one.

The complete argument is in [_proof.md](_proof.md). The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/_index|mixed-filter research owner]] explains its role in
the original-source coverage attempt and retains the full boundedness consumer.

## How to verify

Read the exact statement and proof. From the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence/main.py
```

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence/_index|evidence page]] states the exact finite
coverage. The symbolic argument, not the finite replay, supports the
all-parameter conclusions.

## Roadmap

The balanced finite construction is complete at author standing. A concrete branching language avoids both this family and the original coin factors. Covering one prescribed infinite integer tape remains open.
