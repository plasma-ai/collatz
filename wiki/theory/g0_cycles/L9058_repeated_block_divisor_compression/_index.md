---
name: theory/g0_cycles/L9058_repeated_block_divisor_compression
desc: "A complete repeated-block source has a fixed resultant that bounds every ordinary positive member."
tags: []
sources: []
id: L9058
statement: |
  Use T_w(x)=(3^K x+N(w))/2^A, with K=length(w) and A=sum(w).
  For positive-exponent words U,V with V nonempty and U possibly empty,
  put W_n=UV^n and R=D(V)N(U)-N(V)D(U), where D(w)=2^A-3^K.
  For every n>=0, D(V)N(W_n)-N(V)D(W_n)=3^(nK(V))*R.
  If D(V)>0, R!=0, and W_n is an ordinary positive source, then
  0<D(W_n)<=abs(R) and D(W_n)|R. There are finitely many such n.
  With h=gcd(D(U),D(V)), gcd(D(W_n),R)=h*gcd(D(W_n)/h,N(W_n))
  whenever D(W_n)>0; for h=1, divisibility by R is equivalent to
  ordinary closure. If R=0, every positive W_n has cycle point N(V)/D(V).
  In particular, with A=11212, B=21212 and B2=221212, every positive
  source A^r B^n or A^r B^n B2 for r in {1,2} and n>=0 is nonordinary.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:21:05Z
---

# theory/g0_cycles/L9058_repeated_block_divisor_compression

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9058_repeated_block_divisor_compression/_proof|_proof]]: A complete repeated-block source has a fixed resultant that bounds every ordinary positive member.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is the
mathematical warrant; the exact executable checks are author evidence,
not independent verification.

The [[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/_index|cyclic-anchor account]]
explains this claim's role in the complete ordinary-source supplier sketch
and preserves the failed stronger inferences. It does not settle the
arbitrary binary or nonbinary supplier.

**How to verify.** Read the proof and run the command in the
[[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/_index|shared evidence account]],
which states the exact finite coverage and its limitations.

## Roadmap

The stated result is complete at author standing. The research account names
the additional source-selection hypotheses needed for a uniform supplier.
