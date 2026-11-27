---
name: research/g0_cycles/nonaffine_words/cut_batches/failures
desc: "Exact transfer counterexamples, necessary-only kernel bounds, and the scope of cut and batch controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/nonaffine_words/cut_batches/failures

***

These controls locate failures in the
[[research/g0_cycles/nonaffine_words/cut_batches/_index|whole-source selection sketch]].
They do not classify every non-affine operation.

## Closed multiplier does not transfer a zero carry

For the unit-forcing 5x+1 cycle through 13, the word (1,1,5) has
D_s=3 and C_s=39. Its arc (1,1) has D_u=-21 and C_u=7. Although
3 divides both determinants and the source carry, it does not divide
the arc carry. The arc runs 13->83; -21 does not divide 70. Its repeated
fixed point is -1/3. The failure occurs at carry transfer, before any
positivity test. A two-arc zero-sum relation does not make either arc sum zero.

Shared-prime cuts also omit useful determinant-one targets: the 3x-1
cycle through 17 has no proper 139-congruent cut but does contain the
word (1,2), giving the smaller positive cycle (5,7). At the source 5,
only constant positive cuts are admitted. A nontriviality guard is essential.

Checking prime divisors without multiplicity is insufficient. For m=3,
d=7 and word (1,1,1,5), the determinant is 175=5^2*7 and d*C=455.
Every prime divisor cancels at least once, but the fixed point is 13/5.
All retained admission tests use the whole determinant.

## The positive proper cut is retained

For w=(1^12,2,3,7), d=13*186793, all 36 proper cuts whose multiplier
closes modulo 13 include 16 native-integral cases: fifteen negative
all-ones fixed-point presentations and the positive arc (1,1,1,2,3)
starting at phase 9. No proper cut closes its multiplier modulo 186793.
The positive case has native target p*(227,347,527,797,601), actual period
5 and normalized conductor 13. A truncated display of accepted cuts
cannot establish that every accepted cut is negative.

The complete cut/two-arc test covers 11734 identities on its stated controls.
Arbitrary strict submultisets with unrestricted ordering add a larger test:
the prime source has 1041 primitive necklace representatives and exactly
four nonconstant admitted targets, with normalized maxima
797/13,905/13,665/13,761/13. For U_0=(2,3,7) at native forcing 4069,
the same class has no nonconstant admitted output. This excludes only
that specified submultiset class on U_0, not unrestricted language coverage.

## Necessary subgroup size is not availability

The [[theory/g0_cycles/L2812_kernel_multiset_transport/_index|kernel exchange bound N<2KA]]
is necessary for a nonidentity prefix-multiset exchange. It does not imply
that an exchange exists or improves primitive rank. Leastness cannot turn
it into N>4K^2 without a separate availability theorem.

For 5x+1, the cycle (1,3), word (1,4), is the positive cycle of least
primitive odd period. Its D=7 and N=6. There is no positive integer fixed
point, and the complete period-two census gives only that necklace.
The source through 17 is least only within its counts (3,7), not globally.
In that same-count class, the words (1,1,5) and (1,3,3) do share the
kernel multiset modulo 3; their maxima are 83 and 43.

The stronger ordinary-shaped changed-forcing control is the least
nonconstant 3x+5 cycle (23,37,29), word (1,2,2). It has D=5>0,
A=5<2K, minimum greater than 1, and N=4. The complete census through
period 3 contains fixed 1 and 5 and the two nonconstant cycles with
maxima 37 and 49. This refutes a forcing-independent converse, not an
ordinary-only theorem whose essential hypothesis is d=1.

The formal polynomial 2-variable carry C_w(u,v) has u-degree below A,
so u^A-v^K cannot divide it. That fact does not classify every
source-conditioned identity after specialization at (u,v)=(2,3), nor
does it require every useful construction to factor D explicitly.

Parity complementation keeps shortcut length A and changes odd count K
to A-K. For a nontrivial positive ordinary source A<2K, its target has
A>2(A-K), incompatible with the necessary integer-cycle bound A'<=2K'.
The complemented fixed point is positive rational, not an ordinary
integer target. More generally a fixed-length odd-count reduction still
needs its target's own A'<=2K' guard.

## Batch admission can bypass every failed first merge

All 48 nonnegative pair/clock choices on the prime source fail positive
native integer admission. Nevertheless nine merges (1,1)->1 followed
by (3,7)->3 emit (1,1,1,2,3), whose final native cycle is integer.
The first intermediate word is nonintegral. This refutes the inference
that failure of every admitted first merge forbids an admitted batch.

The [[theory/g0_cycles/L2815_prime_lower_cycle_batch_cost/_index|sharp cost theorem]]
improves this example to five merges through a repeated target and proves
the lower bound for every nonconstant lower-period native output. It also
repairs the two nonnegative-clock five-merge failures with clock insertion.

Across the retained controls, 210 nonnegative pair choices and 116
negative-clock choices check exact forward admission and inverse rows.
The 5x+1 sources through 13 and 17 merge to the true cycle (1,3), using
r=2 and D_t=7 dividing donor+1. The negative-clock tests add no positive
nonconstant target. Their finite range is complete for positive integer
outputs, using A_target<=(K-1)*ceil(log2(m+|d|)); the code uses the safe
integer upper bound bit_length(m+|d|). For the prime source the complete
lower-period classification rules out all single merges, including
unbounded clock insertion, because 14 is not divisible by 5.

## The unrepaired link

Whole-source closure has not been shown to select primitive target carry
residues at every required prime power. The determinant gcd identities
locate where source-prime information might transfer; they do not prove
that transfer. Repetition cancels its geometric factor but leaves the
primitive target denominator unchanged.

Full positivity, final integer output, literal closure and an exact
decorated inverse still permit the trivial target 1. The missing input
is a source-conditioned cancellation and noncollapse theorem. It is
unproved here, not refuted for ordinary sources. The larger batch range
and changed-forcing successes do not discharge that input.
