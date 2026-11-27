---
name: theory/models_computation/L7716_joint_radix_windows/derivation/periodic_tails
title: "Exact periodic digit tails"
desc: "Remainder counts control finite-block laws and the extremal word-cost rates of the literal tails."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Exact periodic digit tails

***

The following remainder counts supply the periodic tails. They concern
ordinary finite digit words, not generic infinite Collatz trajectories.

For h>=3, powers of three modulo 2^h run through exactly the residues
congruent to 1 or 3 modulo 8. Indeed, 3 has order 2^(h-2), as follows
inductively from v2(3^(2^k)-1)=k+2 for k>=1; its powers belong to those
two classes, which have that cardinality. The ternary expansion of 1/2^h
therefore has period 2^(h-2). An ell-block has value floor(3^ell x/2^h)
for one of these remainders x. Its interval has length 2^h/3^ell, and
contains the mean number 2^(h-2)/3^ell of permitted residues with error
at most two. Thus every fixed block law tends to uniform as h grows.
Any cyclic rotation and either reading direction have the same conclusion.

Similarly, 2 has order 2*3^(j-1) modulo 3^j. The identity
v3(2^(2*3^k)-1)=k+1 follows inductively by binomial expansion. For a
unit numerator a with -3^j<=a<0, the 2-adic expansion of a/3^j is purely
periodic of that length. Its remainders run through the units in
(-3^j,0), and the ell-bit value is a remainder times 3^(-j) modulo 2^ell.
Counting units of that interval in each residue modulo 2^ell gives error
at most two from 2*3^(j-1)/2^ell. Again the fixed block law tends to
uniform, including in reverse reading.

For a deterministic machine in one closed component, partition a long
periodic word into ell-blocks and bound each block cost by the smallest and
largest costs over all incoming states. Average the partitions over every
possible block offset. The preceding block law and the concentration
derivation's estimates give limiting extremal rates within O(ell^(-1/2))
of the stationary mean, after the period parameter tends to infinity.
Then let ell grow. No normality at one fixed stride is asserted.

For a positive-product min-plus machine, the free block costs give the
lower bound. The first positive-product occurrence joins consecutive
blocks for an upper bound. Its waiting time has bounded uniform mean;
use a bounded truncation, the periodic block count, then let the
truncation grow. Average all block offsets as above. These bounds make
the extremal periodic cost rates converge to the free uniform mean.

The common rate need not hold for a sparse system whose available final
paths select different closed support classes. The shared finite evidence
checks available initial and final paths and all period-count phases.


## Verification record

Author-recorded argument, tier 0. The full argument on this page has been
checked by its author, with exact finite controls in the linked evidence.
There is no independent examination, Lean proof, or external mathematical
premise. The finite checks do not prove the limiting estimates or the
universal exclusion. The Collatz conjecture remains open.
