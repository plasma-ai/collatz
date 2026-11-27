---
name: theory/g0_cycles/L12352_primitive_sparse_binary_sources
desc: "Primitive binary sources can have composition count arbitrarily small relative to their complete numerator gcd."
tags: []
sources: []
id: L12352
statement: |
  For each of the block pairs V=122,W=212 and
  V=11112121222222122,W=11121121222222122, let k be the block length,
  a its exponent sum, p=n,q=n+1 with n>=2, d=2pq, and choose W at block
  positions j=0 mod 2p or j=1 mod 2q and V elsewhere. The resulting
  binary word w_n is primitive, has K=kd,A=ad,D=2^A-3^K>0, and native
  forcing c=D/gcd(N(w_n),D) with log(c)=O(sqrt(K)). Moreover
  binomial(A-1,K-1)/gcd(N(w_n),D) tends to zero. For n=80 the two
  (K,A; bits(c),bits(G),bits(count)) tuples are
  (38880,64800;1602,63199,62909) and
  (220320,349920;8644,341277,332749), respectively.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12352_primitive_sparse_binary_sources

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12352_primitive_sparse_binary_sources/_proof|_proof]]: Primitive binary sources can have composition count arbitrarily small relative to their complete numerator gcd.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks have not received independent examination. L526 and both ordinary selection gaps remain open.

**Role.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/_index|The complete-source sketch]] states the ordinary binary and nonbinary obligations.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence/_index|The shared evidence account]] gives exact inputs, replay commands, coverage and limitations.

## Roadmap

The stated result is complete at author standing. Uniform selection for arbitrary ordinary sources is not claimed.
