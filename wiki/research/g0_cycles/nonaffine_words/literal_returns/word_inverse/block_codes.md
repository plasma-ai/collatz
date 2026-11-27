---
name: research/g0_cycles/nonaffine_words/literal_returns/word_inverse/block_codes
desc: "Exact block-code scope, failed denominator inference, zero-background conservation, and finite conditional constructions."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/nonaffine_words/literal_returns/word_inverse/block_codes

***

All calculations here are author-recorded. The
[[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/_index|ordinary source-selection sketch]] remains open.

## Clock and inverse scope

A continuous map on one-sided binary tapes commuting with shift is a finite
future-window rule: compactness gives a common finite cylinder length for
coordinate zero, and shift commutation gives the same rule at every coordinate.
The converse is immediate. The inverse branches 2z and (2z-1)/3 determine
one residue modulo 2^n for each length-n parity prefix, proving the usual
2-adic parity conjugacy directly. This description alone does not preserve
ordinary integers.

A commuting rule sends a periodic tape of length A to a tape whose actual
shortcut period divides A. Its odd period need not decrease. The width-two
OR rule sends 110000, anchored at 1/11, to 110001, anchored at 47/37:
the odd period increases from two to three. The identity also shows that
integer preservation does not imply strict rank decrease.

Arbitrary inverse tapes need not form a finite set: the constant-zero rule
has every infinite input tape as a preimage. Restricting to the retained
A-periodic source presentation makes the inverse a finite word problem.
A decorated inverse retaining the source word is conditional on full source
admission, not unrestricted inverse preservation.

## Denominator inference and its surviving part

At fixed length and one-count, write the source and target anchors as C/D
and C'/D. Then

    denom(C'/D) | denom(C/D)  iff  gcd(D,C) | C'.

It does not imply D|(C'-C): words 100 and 001 have D=5, carries 1 and 4,
and equal reduced denominators. For an ordinary source D|C, the criterion
does become D|C'. That stronger source premise cannot be dropped.

A useful partial statement survives. Suppose a finite rule has f(0^r)=0,
is not identically zero, and transports reduced denominators on every positive
periodic rational. Place a fixed finite cluster of k ones after r initial
zeros, with arbitrarily much trailing zero padding. Both source and output
clusters then stay in a fixed interval of positions, so their carries C,C'
are bounded as the period length n grows. If the output has k'>0 ones,
denominator transport gives

    2^n-3^k' divides C'*(2^n-3^k).

For k'!=k the determinant gcd is bounded by |3^k-3^k'|, contradicting
the growing first determinant. A surviving cluster therefore conserves its
one-count. If a nonempty cluster were erased, adjoining a separated surviving
cluster would violate the same conclusion. Every nonempty finite cluster
thus conserves its count. Padding many copies of a periodic word makes its
per-copy defect dominate the bounded endpoint correction, proving conservation
of its presented one-count too.

This argument does not classify number-conserving rules as projections.
For f(0^r)=1, complementing the output is not known to preserve the arithmetic
premise. An all-width denominator-rigidity theorem is therefore open here.
The corpus L4280/L4281 have a different, stronger preservation premise on
the whole positive basin of 1; they are not substituted for this premise.

The finite window checks are narrower. On the explicit retained five integer
cycles, the 3x+1 and 3x-1 maps each admit 10 width-three and 576 width-four
rules; the 5x+1 controls admit 7 and 120. None exchanges the two retained
nonconstant cycles for its map. These are tests of the stated controls,
not a proof that there are no other integer cycles.

For all positive-determinant tapes through length 14, the only width-four
rules transporting denominators, either exactly or by prime support, are
the four projections and two constant rules. The test includes zero tapes,
which cannot exclude a rule because both possible constant outputs have
denominator one. It supplies a counterexample tape for every other rule;
it does not quantify over larger windows. On the prime source, 37744
width-four rules give positive p-cancelling images with smaller odd count
and primitive shortcut length greater than two; none is an ordinary integer.
That stated filter permits constant odd rational cycles and is not called
a nonconstant-cycle enumeration.

## Disjoint moves and actual weighted tails

Replacing a block v0 by 0v changes its carry by
2^(prefix length)*m^(suffix one-count)*C(v); the reverse move negates it.
Disjoint moves preserving the block counts add their changes. On a native
integer source of forcing d, admission is D|d*Delta C; on an ordinary source
it is D|Delta C. The whole source, target and original rank still need checks.

The assertion that only rotations survive is false. In 5x+1, moving the
disjoint intervals [0,3) and [3,7) of 1100001 gives 0110010. The carry
increases from 99 to 102, D=3, and the odd target (17,43,27) has smaller
maximum than the source through 13. Forcing 295 also has a genuine period
6-to-3 output. In contrast, the forcing-83 test has 25855 anchored candidates
and only 20 native integral candidates, all rotations. The prime-source test
has 6870 anchored candidates and 6439 accepted choices, representing 504
period-15 target cycles: 463 retain denominator 13p and 41 retain p. None
removes p. These are finite tests of single or paired disjoint moves only.

A hybrid applies a block rule to an actual weighted return and its actual
eventual tape. It cannot assume that a seed has the source tail. For unit
forcing, a finite prefix preimage of Y is (2^L*Y-C)/3^k. Every prime power
of the reduced denominator of Y that is prime to 6 survives in this preimage.
A prefix cannot repair a nonintegral periodic tail.

Nevertheless the hybrid can improve a tail already obtained. The 576
retained width-four rules on 16 actual cleared starts give 8024 nonintegral
native tails, 228 nonintegral prefixes over integral tails, 272 nonpositive
images, 580 unchanged nontrivial tails, and 112 changed positive nontrivial
tails. The last cases occur on the prime control and give four five-cycles.
Rule 43162 sends 599/13 to 653/13 on (653,493,373,283,431)/13, improving
the intermediate maximum 905/13. The target maximum 1121/13 from rule
51912 improves the original period-15 rank but not that intermediate
period-five rank. Those comparisons are distinct.

## Source-conditioned selection

For each width, partition source positions by their future windows. Fix the
first input bit on every window of the explicit control set in
[[theory/g0_cycles/L2806_source_conditioned_word_rule/_proof|the rule's proof]], and enumerate assignments
on the remaining source classes. Test full native integrality, positivity
and smaller actual primitive odd period. No target word is supplied.

For the prime source, widths through eight have no accepted assignment.
Width nine has 19 free classes and 524288 assignments, exactly one accepted.
The [[theory/g0_cycles/L2806_source_conditioned_word_rule/_index|retained rule]]
gives (11111000)^3 and primitive odd cycle (211,323,491,743,1121)/13.
It fixes that control set pointwise, but sends ordinary 169 to
4591/3. Thus its integer admission guard remains essential. Interpolating
the already specified five-cycle with maximum 905/13 while fixing only the
five unit control tapes instead requires width ten; that target-conditioned
interpolation has a different scope.

Commuting rules also cannot implement every variable-clock descent. The
3x-1 source through 17 has shortcut period 11, while the smaller cycle
through 5 has shortcut period three, which does not divide 11. The weighted
constructor permits the required clock change.

The [[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/_index|exact evidence]] reconstructs all finite tests and the
ordinary counterexample. No finite control set supplies uniform ordinary
coverage, and the all-width rational classification remains open.
