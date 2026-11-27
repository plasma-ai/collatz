---
name: theory/g0_cycles/L9079_conductor_local_multiplier_coverage
desc: "A complete-gcd literal fold of a binary source need not lie in the conductor-local polynomial multiplier module."
tags: []
sources: []
id: L9079
statement: |
  For every primitive binary source w with D=2^A-3^K>0 and A<2K,
  let G=gcd(N(w),D) and compare primitive rank
  R=(A_root-K_root, number of root exponents above one, min_i N_i/G)
  at the original source forcing D/G. Every positive same-cell target t
  with gcd(N(t),D)=G and R(t)<R(w) admits
  P_t=U P_w in R_D[z]/(z^K-2^A), where
  P_w=sum_i 2^S_i z^(K-1-i) and R_D={a/b:gcd(b,D)=1}.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:33:27Z
---

# theory/g0_cycles/L9079_conductor_local_multiplier_coverage

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9079_conductor_local_multiplier_coverage/_refutation|_refutation]]: A complete-gcd literal fold of a binary source need not lie in the conductor-local polynomial multiplier module.

***

**Conventions.** The numerator is $N(v)=\sum_i3^{k-1-i}2^{S_i}$ for a word of length $k$, where $S_i$ is its prefix exponent total. A binary word has exponents in $\{1,2\}$. Rotation indices are cyclic, and primitive rank uses the actual minimum at the original source forcing.

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md) states the complete argument and finite scope. No independent review or proof of L526 is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/_index|The complete-source sketch]] places this result against the two ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence/_index|The shared evidence account]] gives exact inputs, full command, arithmetic, coverage and limitations. Uniform conclusions require the written proofs, not extrapolation from a finite test.

## Roadmap

The stated native or module coverage claim is refuted. Its ordinary-only replacement remains open in the linked sketch.
