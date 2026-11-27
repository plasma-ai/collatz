---
name: theory/g0_cycles/L9080_marked_source_divisor_transport
desc: "Source-paid marked seeds have exact whole-numerator and intermediate phase transport at every same-count return."
tags: []
sources: []
id: L9080
statement: |
  Let w=(e_0,...,e_(K-1)) be a positive-exponent word of total A,
  with D=2^A-3^K>0,
  G=gcd(N(w),D), c=D/G, and X_j=N(rotation_j(w))/G.
  Choose rational coefficients a_j and t such that
  Y_0=sum_j a_j X_j+t*c is a positive odd integer.
  If its actual odd 3x+c orbit returns after K odd steps with
  positive exponent word f of total A, then
  N(f)=sum_j a_j N(rotation_j(w))+t*D and
  gcd(N(f),D)=G*gcd(Y_0,c). The intermediate charts
  Y_i=sum_j a_(j,i) X_(j+i)+t_i*c are given exactly by
  a_(j,i+1)=2^(e_(j+i)-f_i)*a_(j,i) and
  t_(i+1)=(3t_i+1-sum_j a_(j,i))/2^f_i.
  Every a_j returns to its initial value; t_K=t_0 is equivalent
  to the full numerator identity. At actual c=1 the full gcd is D.
  These conclusions are conditional on the complete return and do not
  assert existence of a strict primitive-rank target.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:33:27Z
---

# theory/g0_cycles/L9080_marked_source_divisor_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9080_marked_source_divisor_transport/_proof|_proof]]: Source-paid marked seeds have exact whole-numerator and intermediate phase transport at every same-count return.

***

**Conventions.** The numerator is $N(v)=\sum_i3^{k-1-i}2^{S_i}$ for a word of length $k$, where $S_i$ is its prefix exponent total. A binary word has exponents in $\{1,2\}$. Rotation indices are cyclic, and primitive rank uses the actual minimum at the original source forcing.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete argument and finite scope. No independent review or proof of L526 is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/_index|The complete-source sketch]] places this result against the two ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence/_index|The shared evidence account]] gives exact inputs, full command, arithmetic, coverage and limitations. Uniform conclusions require the written proofs, not extrapolation from a finite test.

## Roadmap

The stated theorem is complete at author standing. The ordinary target selector remains open.
