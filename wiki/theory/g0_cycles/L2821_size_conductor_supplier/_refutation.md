---
name: theory/g0_cycles/L2821_size_conductor_supplier/_refutation
desc: "A full-conductor forcing-125 half source and an exact finite minimum bound refute the universal shorter-count supplier."
tags: []
sources: []
created: 2026-10-28T23:10:00Z
updated: 2026-10-28T23:10:00Z
---

# theory/g0_cycles/L2821_size_conductor_supplier/_refutation

***

This is an author-recorded refutation of the statement, not a failure
of a proposed proof. It does not refute the ordinary q=1 instance or
the positive ordinary cycle conjecture.

## The complete source

Take two distinct words of counts (t,R)=(37,59):

```text
u=(1,1,1,2,1,2,1,1,5,4,1,1,1,1,1,1,1,5,1,
   1,2,1,1,2,2,1,1,1,2,1,1,2,2,1,4,1,1)
v=(1,1,1,3,4,4,1,1,1,1,1,2,1,2,1,4,2,1,1,
   3,2,2,1,1,1,1,1,1,1,1,1,3,1,1,2,1,2).
```

At forcing 125, uv starts at 28211, reaches 24211 after u and
returns to 28211 after v. All 74 odd states are distinct. The least
is 899 and the greatest 181729. Every edge satisfies
3x_i+125=2^e_i x_(i+1) with positive odd x_(i+1), so each exponent
is its literal valuation. The
[[theory/g0_cycles/L2821_size_conductor_supplier/evidence/_index|executable evidence reconstructs the entire source from 899 and checks the displayed rotation]].

For these halves,

\[
 D=2^{59}-3^{37}=126176846412426125,\qquad
 E=2^{59}+3^{37}=1026744658194420851.
\]

The half equations give

\[
 \frac{C(u)-C(v)}{E}=\frac{24211-28211}{125}=-32,
 \qquad \gcd(D,C(u)+C(v))=D/125.
\]

Thus the full plus factor cancels, and
[[theory/g0_cycles/L2817_weighted_trace_admission/_index|L2817's full conductor identity]]
gives q(uv)=125. Directly,
(2^118-3^74)/gcd(2^118-3^74,C(uv))=125 as well. In unit-forcing
coordinates the minimum is 899/125>3. All the claim's hypotheses
hold, including the complete prime power 125 and positivity at every
literal phase.

## Exhaustion of every possible target

Suppose a word f of counts (37,59) had q(f)|125. Scaling its
positive unit-forcing rational cycle by 125 would give an odd integer
cycle at forcing 125. If n is its least phase, the product identity
implies

\[
 2^{59}=\prod_{i=0}^{36}(3+125/x_i)\leq(3+125/n)^{37}.
\]

The exact integer comparison

\[
 (3\cdot6221+125)^{37}<2^{59}\,6221^{37}
\]

therefore forces n<6221. Follow all 3110 positive odd starts
1,...,6219 for all 37 accelerated steps and record the total clock.
None returns to its start with clock 59. The only starts returning
after 37 steps are the fixed points 1,25,125, with clocks 259,111,74
respectively. The checker performs these complete iterates without a
clock or minimum early exit.

This finite exhaustion covers every possible f. It also permits a
presented word whose primitive period divides 37, so no primitivity
assumption has been added to the statement. No target of the required
counts is admitted at forcing 125, contradicting the conclusion.

## Scope and a count-changing repair

There is a smaller nonconstant cycle at this native forcing:
(575,925,725), of word (1,2,2) and reduced conductor 5. Hence the
counterexample refutes the prescribed half-count supplier; it does
not exclude all native period descent. The evidence checks that cycle
as a control against confusing the absence of the specified target
with absence of every target.

The source is a cycle of positive integers at forcing 125 and of
nonintegers at unit forcing. It is not an ordinary countercycle.
Neither full plus cancellation nor a large normalized minimum supplies
ordinary admission. Selecting or excluding a source at q=1 remains
open in the
[[research/g0_cycles/nonaffine_words/state_rewrites/_index|ordinary descent sketch]].

The proof is entirely integer arithmetic and the written minimum-bound
reduction. It uses no unproved cycle-classification premise and claims
no independent verification.
