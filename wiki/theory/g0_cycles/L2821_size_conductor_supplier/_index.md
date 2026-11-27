---
name: theory/g0_cycles/L2821_size_conductor_supplier
desc: "Refuted native half-count supplier: a primitive forcing-125 source satisfies the size and plus-factor hypotheses but has no target of counts (37,59)."
tags: []
sources: []
id: L2821
statement: |
  Let u,v be distinct positive-exponent words with common counts (t,R),
  where D=2^R-3^t>0 and E=2^R+3^t. Use the carry C and native conductor
  q of L2817. Suppose E divides C(u)-C(v) and every phase of the
  positive rational unit-forcing cycle uv is at least 3. Then there is a
  positive-exponent word f with counts (t,R) such that q(f) divides
  q(uv); equivalently, a t-step cycle is admitted at the full native
  forcing q(uv). This is a universal statement, with no
  primitive-period hypothesis or ordinary-source coverage assumed.
status: refuted
tier: 0
depends_on: [L2817]
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T23:10:10Z
---

# theory/g0_cycles/L2821_size_conductor_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2821_size_conductor_supplier/_refutation|_refutation]]: A full-conductor forcing-125 half source and an exact finite minimum bound refute the universal shorter-count supplier.

[[theory/g0_cycles/L2821_size_conductor_supplier/evidence/_index|evidence/]]: Exact literal source replay, full conductor checks and all 3110 possible target minima for the forcing-125 counterexample.

***

**Standing.** Refuted as stated, at author-recorded tier 0. The
[_refutation.md](_refutation.md) gives a primitive source of counts
(74,118), full native conductor 125 and normalized minimum 899/125>3,
with equal-count halves and complete plus-factor cancellation. No target
of counts (37,59) closes at forcing 125. The
[[theory/g0_cycles/L2821_size_conductor_supplier/evidence/_index|exact replay checks every source phase and every possible target minimum]].
There is no independent verification or keystone assertion. The
ordinary q=1 instance is not refuted by this rational source.

By [[theory/g0_cycles/L2817_weighted_trace_admission/_index|L2817's conductor formula]],
q(uv)=D/gcd(D,C(u)+C(v)) under the plus-factor hypothesis. Define

\[
 Q(t,R)=\{D/\gcd(D,C(f)): |f|=t,\ \sum f=R,\ f_i\geq1\}.
\]

The proposed implication is membership of q(uv) in the upward
divisibility closure of Q(t,R). The size condition implies
3^t<2^R<(10/3)^t: multiply 3+1/x_i around the 2t-step source.
Equality in the upper bound would force every x_i=3, which is not a
unit-forcing orbit. Hence a target of these counts would be nonconstant.
For a primitive ordinary source of length 2t, the proposed target would
be ordinary and have smaller period. The question does not cover sources
without an equal-count half decomposition.

The [[research/g0_cycles/nonaffine_words/state_rewrites/evidence/_index|complete first test]]
checks all fifteen cells 3<=t<=14 in that size-compatible count range.
All 36894 distinct plus-linked pairs in those cells admit a target conductor dividing
their native conductor, even before applying the minimum filter. None
of those source conductors equals 1. This finite result supplies no
universal invariant; the refutation has t=37.

The size condition cannot be removed. The beta source in the
[[research/g0_cycles/nonaffine_words/state_rewrites/failures|failure controls]]
has counts (12,23), full plus cancellation and conductor 191, but no
corresponding twelve-letter target at forcing 191. Its minimum is
47/191. Separate cancellation of 31 and 1327 occurs among target
carries, while their required product 41137 never divides a carry.

## Roadmap

The stated universal implication is refuted. The
[[research/g0_cycles/nonaffine_words/state_rewrites/_index|whole-source sketch still needs ordinary target selection or exclusion]],
both on equal-half sources and beyond them. Changing the target count
cell repairs this native example: (1,2,2) gives a period-three target
of conductor 5, but supplies no general ordinary selector.
