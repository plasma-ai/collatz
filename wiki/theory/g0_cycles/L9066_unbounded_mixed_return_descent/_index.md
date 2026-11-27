---
name: theory/g0_cycles/L9066_unbounded_mixed_return_descent
desc: "A literal full-divisor supplier for arbitrary S2 runs in a restricted mixed return language."
tags: []
sources: []
id: L9066
statement: |
  Put S1=112,S2=1122,S4=112222 and R_(epsilon,r)=S1^epsilon S2^r S4
        for epsilon in{0,1},r>=0. Every primitive positive ordinary source
        that is cyclically a concatenation of these returns has a positive
        ordinary target with the same K,A and fewer exponents above one.
        Primitive target reduction is strict in (A-K,b,min x). The literal
        construction obeys486N(t)=499N(w)+149D(w), and rationally gives
        gcd(N(t),D)=G*gcd(499,D/G), where G=gcd(N(w),D).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9066_unbounded_mixed_return_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9066_unbounded_mixed_return_descent/_proof|_proof]]: A literal full-divisor supplier for arbitrary S2 runs in a restricted mixed return language.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
contains the argument at this standing. Exact computations are author evidence,
not independent verification or a proof of the arbitrary ordinary-source supplier.

**Conventions and scope.** An exponent word has positive integer entries. Its affine map is F_w(x)=(3^K x+N)/2^A and D=2^A-3^K. Positive ordinary closure means D>0 and D divides N. Powers repeat whole words.

**Significance.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|The complete-source sketch]] explains
how this restricted result or obstruction bears on least-source descent and
which ordinary hypotheses remain unproved.

**How to verify.** Read the argument and run the full command in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/_index|shared exact evidence account]]. It states the
finite domains, required inputs and limits of the computation.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|remaining binary and nonbinary ordinary selection gaps]]
are separate open questions.
