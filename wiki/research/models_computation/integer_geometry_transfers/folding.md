---
name: research/models_computation/integer_geometry_transfers/folding
title: "Parity folding and positive integer transfer"
desc: "Successor-consistent block quotients, short-rule classification, and failures of integer and original-label transfer."
tags: []
sources: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-26T08:11:11Z
---

# Parity folding and positive integer transfer

The proposed route to exclusion of all nontrivial positive integer cycles
uses a block operation on the exact parity itinerary, then returns to the
original affine dynamics. The operation is a valid successor-consistent
quotient. Its positive integer transfer fails for all contiguous parity-sum
folds except the identity, and every block rule of width at most four with
that transfer is an ordinary iterate. No cycle-shortening supplier survives
these tests. This is a scoped obstruction, not a cycle-exclusion proof.
All retained proofs and computations are author-recorded. The exact
short-rule classification is
[[theory/models_computation/L5120_short_block_integer_rigidity/_index|L5120]],
and the unbounded contiguous-XOR obstruction is
[[theory/models_computation/L5121_xor_fold_integer_obstruction/_index|L5121]].

## Source operation and checked scope

Kraft and Monks, *On conjugacies of the 3x+1 map induced by continuous
endomorphisms of the shift dynamical system*, February 10, 2010 manuscript,
defines the operation on pp. 1–3. Theorem 1, p. 2, identifies when its
coimage quotient is conjugate to the full 2-adic map; Theorem 2 and
Corollaries 3–4, p. 3, give a surjective family with finite fibers.
The [[../library/kraft_monks_2010_shift_endomorphisms/_index|source card]]
identifies the manuscript and its quotient theorem. The cited operation is
also available in the [author manuscript](https://monks.scranton.edu/files/pubs/KraftMonks.pdf).

The statements on pp. 2–3 were inspected as page images. The elementary
arguments in Lemmas 14–17, the forward direction of Theorem 1, and Theorem 2
were checked in the transcription against the explicit construction below.
This is not an audit of the whole paper or of every predecessor used for
the 2-adic conjugacy. No general source theorem supplies an integer transfer.
The finite computations use affine reconstruction directly and do not
depend on an unexamined arithmetic assertion in the source.

Write T(x)=x/2 for even x and (3x+1)/2 for odd x. For an odd-denominator
rational, parity means its parity in Z_2. Let Q(x) be the successive parity
sequence and Phi its inverse. A block rule f on k bits produces

    (f_infinity(b))_i = f(b_i,...,b_(i+k-1)),
    H_f = Phi f_infinity Q.

A sliding rule commutes with shift, so H_f T = T H_f. Consequently
H_f(x)=H_f(y) implies H_f(Tx)=H_f(Ty); the quotient successor is
well-defined. The map [x] -> H_f(x) is injective by the definition of the
fibers and onto the image of H_f. If f_infinity is onto, that image is all
Z_2, giving the stated conjugacy. These facts supply successor consistency,
not positive integrality.

For M_k(b)=sum b_j modulo 2, any prescribed output has exactly 2^(k-1)
preimages: choose the first k-1 input bits, then solve successively for the
next bit. Thus each M_k is onto. Given a cycle of least period n, its image
has period dividing n, but the period need not fall. In particular the
3x-1 control through 5 is merely rotated by M_2.

## Complete proposed implication

Suppose one could choose a block operation for each nontrivial positive
integer cycle with these three properties:

1. Its image is again a positive integer cycle for the literal 3x+1 map.
2. The image has strictly smaller least period.
3. If the image is {1,2}, the original cycle is {1,2}.

Choose a nontrivial cycle of least period. Its image, if nontrivial, violates
minimality; if trivial, property 3 is a contradiction. This proves the
whole no-cycle target conditionally. Properties 1–3 are separate transfer
obligations. The theorem's quotient construction proves none of them.

Demanding property 1 on every positive integer is a natural stronger
supplier. It is decisively false for the folds below and forces ordinary
iterates in the complete short-block class. Restricting property 1 to
hypothetical cycles avoids the transient witnesses, but leaves a new,
unproved integer-cycle hypothesis; the tests do not refute that restricted
hypothesis for every possible block rule.

## Every nontrivial contiguous XOR window fails

For k>1 the following exact witnesses hold:

| k | input | H_Mk(input) |
| --- | --- | --- |
| k=0 modulo 4 | 1 | 0 |
| k=2 modulo 4 | 1 | -1 |
| k=3 modulo 4 | 4 | 1/3 |
| k=1 modulo 4, k>=5 | 8 | 7/3 |

Here is a proof for all widths, independent of the finite tests.
Q(1)=(10)^infinity. An even window contains k/2 ones, so its image is
constant zero or constant one. Their affine realizations are 0 and -1.
For k=4t+3, Q(4)=00(10)^infinity has output 11(01)^infinity.
The latter's tail starts at 2. Inverting the first two odd branches gives
2 -> 1 -> 1/3. For k=4t+1 with t>=1,
Q(8)=000(10)^infinity has output 100(10)^infinity. Its tail starts at 1;
inverting the two zero branches and then the first odd branch gives
1 -> 2 -> 4 -> 7/3. The back arrows here are inverse affine branches,
not claims about integer predecessor availability. Their failure of
divisibility by 3 is precisely the lost integer information.

The formulas were checked at every width 2 through 21. The proof, not that
finite range, establishes the result for all k. In particular M_3 fixes
the terminal cycle as a set but sends 3 to 2/9 and 4 to 1/3.

## A complete nonlinear short-block test

For 1<=k<=4, if H_f takes every positive integer to a positive integer,
then f(b_0,...,b_(k-1))=b_j for some j<k. Conversely each projection
has this property, since H_f=T^j.

The forward direction has a finite exhaustive certificate. Enumerate all
2^(2^k) truth tables and reject a table if one of the actual starts
1<=n<=27 has H_f(n) outside the positive integers. Every such start is
iterated to {1,2}; no unproved convergence statement is used. Apply the
rule to the finite prefix and the complete periodic tail, then reconstruct
the exact rational by inverse branches. The survivors are:

| width | tables | last necessary start | surviving truth-table masks |
| --- | --- | --- | --- |
| 2 | 16 | 9 | 10,12 |
| 3 | 256 | 27 | 170,204,240 |
| 4 | 65536 | 27 | 43690,52428,61680,65280 |

The mask's bit at index sum b_j*2^j is f(b). These masks are exactly the
coordinate projections. A shorter rule can be padded with ignored inputs,
so the width-four exhaustion also covers widths one through three. Each
surviving projection acts as an iterate on all integers, not merely on the
test set. On a cycle an iterate rotates the same cycle, preserving its
least period and its original label set, so it supplies no strict descent.

The complete elimination counts for width four, recording only starts
that eliminate a table, are

    1:32768, 3:9216, 6:6656, 7:1344, 9:720, 12:556,
    15:234, 16:186, 18:130, 19:77, 24:67, 25:54, 27:4.

These are recomputed, not trusted as cached output. A second reconstruction
checks 636 rule/start pairs and their exact successor identities. This is
author-recorded finite evidence, not independent verification. It makes no
classification claim for arbitrary nonlinear rules of larger width.

As a finite-start caution, mask 34 maps every start 1 through 26 to a
positive integer, but maps 27 to 40732929974998128512/243. The rule is
b_0(1-b_1)(1-b_3). It is not onto the full binary shift: an output 1
forces the next output to be 0. Thus this example is only a finite
arithmetic chart, not a counterexample to the source's surjective
quotient theorem. The exhaustive obstruction above includes onto and
non-onto rules and does not depend on this one chart.

## Controls and original-label failure

The exact complete shortcut control cycles are:

| map | start | cyclic labels | odd exponents |
| --- | --- | --- | --- |
| 3x-1 | 5 | 5,7,10 | 1,2 |
| 3x-1 | 17 | 17,25,37,55,82,41,61,91,136,68,34 | 1,1,1,2,1,1,4 |
| 5x+1 | 13 | 13,33,83,208,104,52,26 | 1,1,5 |
| 5x+1 | 17 | 17,43,108,54,27,68,34 | 1,3,3 |

Use the same parity rule and the appropriate inverse affine branches for
each map. Every listed fold preserves exact successors and the literal
offset, but its image of the named start is:

| map and start | M_2 | M_3 |
| --- | --- | --- |
| 3x-1, 5 | 10 | 0 |
| 3x-1, 17 | -1768/1967 | -1319/1805 |
| 5x+1, 13 | 84/103 | 77/3 |
| 5x+1, 17 | -594/497 | -2062/2997 |
| 3x+1, 1 | -1 | 2 |
| 3x+1, 19/5 | 28/23 | 29/5 |
| 3x+1, 5/7 | 2 | 10/7 |

The 3x-1 cycle through 5 fails strict period descent under M_2 and
positivity under M_3. The other three integer controls fail positive
integer preservation for both displayed folds. A coefficient-independent
cycle-exclusion argument would therefore be missing precisely these
hypotheses. There is no suggestion that those controls violate a proved
3-specific exclusion theorem.

The rational 3x+1 cycle (5/7,11/7,20/7,10/7) maps under M_2 to {1,2}.
None of its original labels is 1. Even the terminal-preserving M_3 has
this defect: the six-cycle through 19/37,

    19/37,47/37,89/37,152/37,76/37,38/37,

maps to {1,2}. The source's finite-fiber theorem therefore cannot identify
an image unit with an original unit. These rational fixtures refute the
transfer without an integer hypothesis; they do not supply an integer
counterexample to an integer-only terminal-fiber theorem.

## Integrality and reopening

The exact affine inverse for an odd bit divides 2x-1 by 3. A formal or
2-adic itinerary always permits that division; an ordinary integer needs
divisibility in Z at every inverse branch. This is where a fixed original
integer, rather than a word family or density class, enters. The operation
keeps the literal unit in the branch formula but does not keep that lattice.

The direct family is rejected. A reopening must give an explicit operation
outside the classified class, prove its integer preservation on its actual
domain, prove strict cycle-period descent, and handle the full terminal
fiber. A larger finite prefix of passing starts or the abstract quotient
conjugacy alone does not repair any of those obligations. Wider nonlinear
rules and cycle-restricted operations are not ruled out, but no supported
supplier from either class is in hand.
