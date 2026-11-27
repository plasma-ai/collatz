---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/construction_tests
title: "Ternary guard construction tests"
desc: "Same-count cylinders, a failed affine radix lift, adaptive positive references and exact fractional panels expose the missing pointwise guard constructor."
tags: []
sources: []
created: "2026-10-30T07:48:05Z"
updated: 2026-10-30T08:04:30Z
---

# Ternary guard construction tests

***

All experiments below keep one positive ordinary source fixed unless an
explicit quantified cylinder is stated. Complete finite results, capped
constructions and heuristic searches have different logical scope. These
are author-recorded construction tests, not pointwise coverage results.

Write P=243*2^3940, N=527+P*t, X=2^N and n=(512X-1129)/729.
The prescribed input is the positive ordinary binary-lift parameter in
[[theory/models_computation/source_elimination/L13113_first_integer_reference_entry/_proof|the first-integer proof]].

[[theory/models_computation/source_elimination/L13112_complete_power_reference_bound/_index|The complete reference bound explains why a finite bounded-excess codebook cannot cover the family]].

## Lift the successful ternary codeword

A native inverse word from Y0=T^10(n)=3*2^(N-1)-1 has

    q=[3*2^(N-1+l)-C]/3^o,
    initial C=1; E doubles C; O sends C to2C+3^o and increments o.

Its full price numerator is

    (1024*3^o-2187*2^l)*2^(N-1)+729C-1129*3^o.

For l=24,o=16 the leading margin is positive uniformly in the family. The
known word EEOOEEOOOOOEOEOEOOEOOOOO has guard t=16469 mod3^9.
The period is exact: v3(P)=5 and the order of2 mod3^k is2*3^(k-1).

**Exact finite test.** `evidence/util/guard_code.py` exhausts all735471 words with these
same counts, retaining whole constants and exact guards. They cover1882 of
the19683 parameter classes. In the parent class t=3347 mod3^8, only child
16469 has a certificate; children3347 and9908 have none in this complete
same-price codebook. The hard residue4400 is also absent.

**Variable-word test.** `evidence/util/guard_cover.py` allows changed lengths, odd counts and
separated E blocks while retaining the whole guard and price. Its bounded
construction retains4937 sufficient cylinders but hits its500000-state limit.
It covers neither missing representative within that bound. This is a positive
certificate search, not a complete negative theorem. Its coverage fraction is
not an ordinary-orbit conclusion. The complete reference theorem excludes
the finite bounded-excess codebook variant.

## Preserve finite input digits by a recursive lift

The proposed radix recursion t=3u+d has the exact identity

    N(3u+d)=3N(u)+P*d-1054,
    X(3u+d)=2^(P*d-1054)*X(u)^3.

Consequently a fixed affine Collatz word on n(3u+d) cannot agree with a fixed
affine word on n(u) for infinitely many u: the first side has a nonzero cubic
coefficient in X(u), the second is linear. A finite collection of such fixed
word pairs still cannot cover all u. This refutes the finite affine source
contraction version of the digit lift, not every recursive word construction.

Allowing polynomial states repairs the algebra, but degree becomes3^m under m
successive substitutions; exact accumulated coefficients still encode the old
original. At a zero quotient, no native payment or decreasing integer charge
has appeared. Merely finishing the input digits is not a termination proof.
This is the precise failure point of the proposed simple recursion. Variable
word families or a proved nonlinear certificate transport remain outside it.

## Change the positive reference using the same prescribed input

The repaired constructor chooses the least positive even representative of
2^N modulo3^k, and searches the finite reference kernel for a favorable word.
Each candidate is then checked at the original actual N, including its full
ternary guard and price. This changes the reference; it never changes
the prescribed t.

`evidence/util/adaptive_reference.py` completed the seven distinct reference values

    1436,2894,7268,86000,322196,676490,2802254.

These arise through precision15; repeated precisions can give the same
reference and need not be recomputed in future runs. At1436 there are five
favorable candidates, all rejected by the hard input's whole guards. The other
six have no favorable candidate in their complete finite kernels. The largest
kernel checks all1968112 smaller positive integers and257 target states;
all trajectories terminate, with maximum77952174848. The predeclared size
limit is3000000 reference originals, not a mathematical stopping criterion.

This attempt makes the required transfer computable on finite reference
sets. It does not prove that a useful reference must occur. A radix truncation
can repeatedly land in a nonpaying kernel. Increasing precision indefinitely
without a useful transfer theorem would restate the acquisition gap.

## Cross the ternary guard instead of remaining integral there

For the actual hard input, K=v3(2^N-2894)=7. If the reference donor becomes
q0=a/3^e in lowest terms, a native actual donor requires

    v-p-e=7.                                              (B)

Thus a fractional reference is a specific way to escape the coupled integer
argument. It preserves one prescribed positive input and gives a direct test.

**Positive fractional repair.** The complete e=1,...,4 test checks162604
positive rational references. Every potential payer's positive q0 lies below
(512/729)*2894, so this is an exhaustive class, not a sampled numerator
window. Rational parity is the numerator parity over its odd denominator;
each O reduces its denominator exponent by one. Its first integer head is at
most10298, whose ordinary trajectories are checked. All possible target shifts
and shadows are bounded by their maximum13557212.

The7069578 literal steps yield159 compatible favorable certificates, at
mismatch depths6,8,9,10,11,13,14,16,17,21,23. No depth7 certificate appears.
Full price and ordinary guard checks return no payer for the hard input.
The largest path has168 steps and100 O letters. No arbitrary word-length
cutoff was used for this rational class.

**Negative repair, including unbounded numerators.** Before a rational with
negative value and denominator3^e can reach a positive integer, its first
positive value lies in(0,1/2). Its first positive integer h obeys
h<(3/2)^e-1. For e<=18, h<2031, and the exact integer kernel excludes every
such h from every target3^p*2^s*2894-c. This excludes negative numerators of
all magnitudes, not just a finite panel. The e=19 boundary has a real escape:
(2032*2^19-3^19)/3^19 reaches2031 by19 native O letters. But its composed
guard has mismatch depth6 and fails(B). Its actual test does not pay hard t.

**Additional pointwise repair search.** A width5000 search from the actual
T^10(n), retaining distinct whole constants and admitting up to80 E letters,
checks553402 candidates and finds no payer. It discards states and has no
negative theorem attached. This was a bounded attempt to find a useful
higher-cost word after the exact repairs failed, not an enlarged certified
exclusion or a reason to close the route.


[[theory/models_computation/source_elimination/L13113_first_integer_reference_entry/_index|The first-integer entry theorem strengthens the negative-reference threshold to e>=23 for the same fixed input]].
The e>=19 bound discussed in the elementary kernel test is valid but weaker.
The complete terminal repairs and the remaining two-wait equations are in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/fractional_repairs|the fractional repair analysis]].
