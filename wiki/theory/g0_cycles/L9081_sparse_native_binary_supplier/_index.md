---
name: theory/g0_cycles/L9081_sparse_native_binary_supplier
desc: "All legal dyadic divisions of three signed source contrasts, even on repeated presentations, do not uniformly supply native binary rank descent."
tags: []
sources: []
id: L9081
statement: |
  For every primitive binary source w of counts K,A with
  D=2^A-3^K>0 and A<2K, put G=gcd(N(w),D), c=D/G and
  X_i=N(rotation_i(w))/G. There exist integers a_i with
  sum_i abs(a_i)<=3, an integer h>=0 and a repetition s>=1 such that
  y=c+2^(-h)*sum_i a_i*(X_i-c) is positive odd, its actual odd
  3x+c orbit returns after sK steps with total exponent sA,
  and its primitive rank (A_root-K_root,b_root,actual minimum)
  is strictly below the original primitive source rank.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:33:27Z
---

# theory/g0_cycles/L9081_sparse_native_binary_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9081_sparse_native_binary_supplier/_refutation|_refutation]]: All legal dyadic divisions of three signed source contrasts, even on repeated presentations, do not uniformly supply native binary rank descent.

***

**Conventions.** The numerator is $N(v)=\sum_i3^{k-1-i}2^{S_i}$ for a word of length $k$, where $S_i$ is its prefix exponent total. A binary word has exponents in $\{1,2\}$. Rotation indices are cyclic, and primitive rank uses the actual minimum at the original source forcing.

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md) states the complete argument and finite scope. No independent review or proof of L526 is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/_index|The complete-source sketch]] places this result against the two ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence/_index|The shared evidence account]] gives exact inputs, full command, arithmetic, coverage and limitations. Uniform conclusions require the written proofs, not extrapolation from a finite test.

## Roadmap

The stated native or module coverage claim is refuted. Its ordinary-only replacement remains open in the linked sketch.
