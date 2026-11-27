---
name: research/g0_cycles/nonaffine_words/positive_convolution/repairs
desc: "Exact scope of the failed statistical, binomial, subset, complement and local-regrafting repairs."
tags: []
sources: []
created: 2026-10-27T13:22:00Z
updated: 2026-10-27T13:22:00Z
---

# research/g0_cycles/nonaffine_words/positive_convolution/repairs

***

These checks belong to the
[[research/g0_cycles/nonaffine_words/positive_convolution/_index|literal-convolution descent sketch]].
They decide the scope of particular proposed suppliers. None is a
uniform obstruction to ordinary non-affine descent.

## Counting a second necklace

A second integer necklace in a same-count cell is necessary for a
distinct same-count target, but it need not have smaller original rank.
For 5x+1, all positive compositions with (K,A)=(3,7) give exactly two
integer necklaces: (1,1,5), maximum 83, and (1,3,3), maximum 43.
The latter has another necklace available and no smaller one in that
cell. The exact enumeration and literal integer phases are retained in
the convolution evidence.

A small expected number of necklaces is not a bound for every occupied
cell. Even under a Poisson model of mean E conditioned only on N>=1,
the expected number of other objects is E/(1-exp(-E))-1, not E.
The actual conditioning arising from a fixed ordinary source needs
justification of its own. No independent Poisson law, uniform source
bound, or independence from a conductor gcd is established here.
Statistical sparseness therefore cannot close the ordinary selector or
prove that all future state-dependent operations fail.

## Two dyadic summands

For integers u,v, a sum 2^u+2^v is a single 2,3 monomial only through
the normalized identities 1+1=2, 1+2=3, 1+8=9. Indeed, when
delta=|u-v|>=3, 2^delta+1=3^c forces c even modulo eight. Factoring
(3^(c/2)-1)(3^(c/2)+1)=2^delta forces the two factors to be 2 and 4,
so c=2 and delta=3. The cases delta=0,1,2 are direct.

Consequently an operation consisting of two positive dyadic summands
has carries in {0,1,2}. A permutation with these displacements is,
after shifting all labels once, a global rotation or disjoint adjacent
swaps and fixed positions: an unpaired move to a neighbor forces the
next such move, and continuation around the circle forces a rotation.
Any nonconstant case therefore contains adjacent carries 0,2.

At a carry-0 position a the two summands agree, say both are 2^r;
the target exponent at label a is r+1. At the next source position
both summands have increased by a factor at least two. A carry-2 row
there has exponents differing by three and therefore target exponent
at label a-1 at least r+1. The target difference from a-1 to a is
nonpositive. Thus a valid positive target in this two-summand class
has constant carry. It reduces to a synchronous mixture after reanchoring.

This does not mean every shape-preserving multiplier is monomial.
The exact constant-carry convolution with beta=(1/3,4/3,0) sends
(3,1,1) to (2,2,1), lowering the forcing-five maximum from 49 to 37.
The evidence checks every row. The
[[theory/g0_cycles/L2789_ternary_carry_descent_family/_index|ternary family in L2789]]
supplies nonconstant carries beyond the two-summand restriction.

## Subsets, complement and local attachments

Full conductor cancellation does not force a proper vanishing subset
of its summands. The native 3x-1 cycle through 17 has D=-139 and
summands (729,486,324,216,288,192,128). Their sum is 17*139, but none
of the 126 nonempty proper subsets vanishes modulo 139. An ordinary
positive variant needs an input that distinguishes its domain from
this exact countermodel.

Complementing a shortcut parity word changes its odd count from K to
A-K. This would decrease the first rank coordinate for a nontrivial
ordinary source because A<2K, but complement does not preserve integer
closure. The p=186793 word (1^12,2,3,7) complements to a rotation of
(2,1,2,1,1,1,1,1,14), whose reduced unit-forcing denominator is
16757533. Removing one old factor while introducing another conductor
is insufficient. Complement of the native minus-5 word gives -1/5
under the same minus forcing, losing positive integer closure. The
[[research/g0_cycles/nonaffine_words/closure_failures|denominator-7/3/139 mechanical projections and failed inverse substitution remain separate controls]].

A local 4x+1 regraft retains an actual successor. Any closed target
sharing that state follows the same deterministic orbit, so it cannot
be a different periodic orbit. A global reconstruction must change its
attachments as well as its local word. This is an obstruction to that
particular local closure argument, not to arbitrary reanchoring.

## Consequence for the sketch

The broad maximum claim is refuted by
[[theory/g0_cycles/L2790_positive_convolution_rational_maximum/_index|L2790's upward rational move]].
Its repair is the integer-spacing consumer
[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_index|L2788]], not an assumption that every positive convolution contracts.
The unbounded family and large-carry binary witness show that fixed
small classes are not the full mechanism. The remaining supplier must
couple the exact ordinary source equation, target word and rank guard.
No credible general exclusion of that possibility has been established.
