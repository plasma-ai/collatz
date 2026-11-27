---
name: theory/models_computation/relational_induction/L8266_original_head_two_run_bound
desc: "Open original-top-bit-head bound: two complete source runs per head-certificate letter would close every remaining call."
id: L8266
statement: "Let T be the shortcut 3x+1 map. Let n>3 be odd, b=floor(log2 n), h=n-2^b>1, and assume T^i(n)>=n for every 1<=i<=b. Suppose h first reaches {1,2} at a finite clock t. For odd x>1 define a=v2(x+1), u=(x+1)/2^a, e=v2(3^a*u-1), and the complete native source run R(x)=(3^a*u-1)/2^e with word O^a E^e. Then the source from n enters [1,n) union Orb(h) during its first 2t such runs, with every intermediate source point counted and the original n,h unchanged."
status: open
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:41:11Z
---

# theory/models_computation/relational_induction/L8266_original_head_two_run_bound

[[theory/models_computation/relational_induction/_index|..]]

***

Call this assertion B2. The number t is the original head's first
arrival time, including its consumed shared prefix. It is not the
remaining suffix time, its first-descent time, or its number of runs.
The source can pay inside the final run. A merger is with any point
of the original head's orbit, not only its simultaneous position.

## Roadmap

[[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_index|The top-bit reduction closes the initial prefix and head-one calls]].
On every other call, outer induction supplies the actual smaller head's
finite certificate. B2 would then supply a paid leaf, proving convergence
by strong induction. Thus B2 implies the Collatz conjecture. The converse
is unknown: eventual convergence does not by itself provide this clock
bound. No strictly weaker keystone claim or independent referee ruling
is asserted. An implication to another recognized open problem is none
known here.

Every source run is finite on positive integers. The checker allowing
2t of them has a decreasing natural budget and sound successful leaves.
Its termination permits an unpaid last leaf. Excluding such leaves is
exactly the unproved assertion, not a consequence of the countdown.

[[research/models_computation/relational_induction/top_bit_trace/word_carries|The original-conditioned carry identity gives an exact interface for the missing boundary inequality]].
[[theory/models_computation/relational_induction/L8265_postprefix_center_recharge/_index|The post-prefix recharge family refutes the sum and maximum of two fixed center valuations as candidate ranks]].
Neither result settles B2.

## Counterexamples to weakened provenance or reduced budgets

For n=27,h=11, the head clock is nine and the first source descent
is at clock 59 in source run 15. One source run per head step fails.
Twice the head's suffix length, twice its first-descent clock, and twice
its run count also fail, with budgets ten, ten, and six respectively.
The full budget of eighteen passes this instance.

If h is allowed to be an arbitrary smaller convergent integer, (27,5)
refutes the two-run rule: h has clock three and six source runs remain
unpaid. Re-taking a head from a later source is invalid; after two
source runs from 27, the new top-bit head 57 exceeds the original 27.
The exact failures are retained in
[[research/models_computation/relational_induction/top_bit_trace/failures|the failed-inference record]].

## Finite evidence

The [evidence specification](../../../../research/models_computation/relational_induction/top_bit_trace/evidence/_index.md)
records complete tests below finite source and head bounds, a complete
inverse-certificate tree through depth 60, and exact native recharge
fixtures. All pass the stronger physical-descent version on their stated
domains. The claim remains open, with no verification tier.
