---
name: theory/g0_cycles/L2814_signed_clock_batch_rewrite
desc: "Exact signed-clock pair admission and complete ordered-block reach for whole-word batches."
tags: []
sources: []
id: L2814
statement: |
  For a literal odd integer source cycle with positive exponents,
  odd multiplier m>=3 and odd forcing d,
  replace an anchored pair of exponents (e,f) by e+f-r>=1, allowing any
  integer r. With source length K>=2, determinants D_s,D_t, next source
  phase x_1, alpha=2^max(r,0), beta=2^max(-r,0), and
  H=(beta*m-alpha)*x_1+beta*d, the new fixed point is
  y=x-m^(K-2)*2^e*H/(alpha*D_t), and is integer exactly when D_t|H.
  The inverse is x=[alpha*D_t*y+d*m^(K-2)*(beta*(m+2^e)-alpha)]/(beta*D_s).
  A cyclic ordered partition into n blocks emits a target word in K-n
  adjacent merges exactly when singleton exponents are unchanged and each
  other block emits a positive exponent no greater than its sum for r>=0,
  or any positive exponent for signed r. For d>0 and positive source and
  target cycles, the merges can be ordered with all intermediate rational
  cycles positive. In particular K>=2n suffices for any supplied n-letter
  target under signed clocks; existence of an integer nonconstant target
  is not implied.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:37:04Z
---

# theory/g0_cycles/L2814_signed_clock_batch_rewrite

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2814_signed_clock_batch_rewrite/_proof|_proof]]: Full signed-clock cancellation, decorated inverse, ordered-partition completeness and positive intermediate ordering.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
warrant. The [proof](_proof.md) distinguishes final integer admission from
rational intermediate words and actual primitive period from presentation.

The [[research/g0_cycles/nonaffine_words/cut_batches/evidence/_index|exact finite checks]]
retain all forward and inverse traces, including the negative-clock repair.
The [[theory/g0_cycles/L2815_prime_lower_cycle_batch_cost/_index|complete prime-control instance]]
applies the construction without supplying an ordinary integer target.

## Roadmap

The arithmetic and supplied-word range are proved at author standing.
Uniform ordinary nonconstant target selection remains the open link in the
[[research/g0_cycles/nonaffine_words/cut_batches/_index|whole-source descent sketch]].
