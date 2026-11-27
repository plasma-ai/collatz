---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/scope
title: Failure scopes beyond the integer consumer
desc: |
  Residue, recurrence, quinary and inverse-tree controls with explicit missing inputs.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Failure scopes beyond the integer consumer

***

## Residue bounds and their hypotheses

Let R be the residue modulo 2^L of a two-adic seed, R>=1. If a row
has exact finite valuation P<L, its evaluation at R has the same
valuation. Hence 2^P<=R(|A|+|B|). When 2^P>=R^2 the Euclidean
division 2^P=A R+B, 0<=B<R, gives X>=R/2. This is correct.

The lower bound concerns a maximum over all rows, and requires an
available P with 2 log_2 R<=P<L. It neither concerns every row nor
applies at every growing residue. For example, at z=704 the primitive
row (1,1) has X=1/2. Its existence does not conflict with a much larger
unrestricted maximum.

For an ordinary integer z, the maximum over all primitive directions
has supremum z. This calibration is already retained on moving_banks/
scope.md. It does not identify a constrained finite-budget optimum.

## Growing residues do not force finite nonzero surplus

Unbounded R_L does not imply unbounded finite nonzero X by the residue bound.
The hypothesis needed for its lower bound may never hold. The exact
counterexample to that general bridge is zeta=-1: R_L=2^L-1, whereas
every nonzero finite evaluation B-A obeys

    2^v2(B-A)<=|B-A|<=|A|+|B|.

Thus its maximum finite X is 1 at every admissible precision. More
generally a fixed rational p/q bounds all finite nonzero X by
max(|p|,|q|) when q is odd. These are controls on the bridge, not
counterexamples to DIV+H2 or to L528.

L1014 handles rational nonpositive/nonintegral seeds by allowing an
exactly vanishing two-adic row whose root is not a positive integer.
That is a different nonvanishing convention. For irrational seeds its
geometry-of-numbers argument gives the converse. One cannot replace
those two parts by the restricted lower bound in that bound.

The H2-restricted stopping-time statement is qualitatively equivalent
to L528: take the minimum of a hypothetical divergent orbit, and use
that a non-eventually-periodic ordinary positive orbit visits every
finite set only finitely often. This does not supply a quantitative
O(log z) stopping-time bound. Nor is the least seed in the infinite
non-eventually-periodic H2 class determined by a finite climb census.

## Unrestricted consumer bounds do not bound priced selection

The integer residue is constant, but the priced bank is not its
unrestricted completion. Exact adjacent-bank ratios increase and
decrease in the transport analysis. There is no argument that the entire tuple is
measured by its family-free supremum.

The accompanying assertion that a displayed price comparable to output
height is least possible is not justified. In the original prefix
dictionary, z=2 has R_(2m)=(3^m,2(4^m-3^m)), a primitive row of price
one and height 2*4^m-3^m. No general price lower bound by output height
is available without specifying the dictionary and its weights.

## Quinary control scope

The finite 5x+1 experiment establishes neither DIV forever nor H2
with its full-future quantifier. Its finite-horizon anchors cannot
refute a DIV+H2 implication. L4315's ternary proof uses
3 log_2(3/2)<2; its quinary counterpart fails this argument.
Also L683 is a held ternary reciprocal-sum theorem, with its recorded
source verification at (M,d)=(3,2). A verbatim transfer of that
estimate to 5x+1 has not been supplied here.

The controls still constrain a final proof. The qualitative nonvanishing mechanism transfers to the plus map with p=5, with a changed branch row.
It is an intermediate occurrence theorem, so that transfer is harmless.
No quinary divergence-exclusion conclusion is drawn.

## Other first tests and exact open inputs

These first tests preserve the exact inputs missing from the proposed approaches.

1. **Two-place generating series.** For the periodic word 110,
   G(X,Y)=X^2Y^2/(1-X^3Y^2). At (2,1/3), both sums equal 4 and the
   two-adic seed is -4, the signed cycle control. For p=5 the common
   value is 4/17 and the seed is -4/17. Exact partial sums and both
   tails were checked. This calibrates the rational periodic case,
   not rationality or continuation on arbitrary H2 tapes. For a general
   prefix, the two-place partial sum is exactly C_t and C_t+z=2^t*z_t/a_t.
   No new estimate has emerged from the generating-function notation.
   The proposed use of Polya--Carlson/Borel--Dwork has no specified
   one-variable function satisfying their hypotheses; it is unproved
   here and is not used to predict a natural boundary as a theorem.
2. **Finite climbing residues.** Enumerating ordinary z>=4 with
   z_t>=z through L gives the exact finite minima: z4 for L1--3,
   z8 for L4--6, z28 for L7--58, z704 for L59--80, z10088 for
   L81--104 and z35656 for L105--120. All smaller seeds were tested.
   This is neither the infinite non-eventually-periodic class of the H2 stopping-time question nor a proof of H2-restricted asymptotic escape.
   A fit to these six plateaus supplies no parity-statistics theorem.
3. **Backward integral replacements.** Instead of enumerating every
   formal word, enumerate the exact inverse branches 2y-1 and 2y/p
   (the latter only if p divides y). At depth 20 the four ternary
   endpoints from z=28,704,77032,63728128 have respectively
   780,781,725,822 integral predecessors, yet each minimum equals
   its original seed. The quinary z22 endpoint has 88, again with
   minimum 22. Full branch-count tables and Haar comparison values
   are retained. Integral abundance does not force a smaller seed
   in these tests. A globally minimal hypothetical counterexample
   could be contradicted by such a smaller predecessor, but no
   selection theorem producing one is supplied.

These are failed first constructions at explicit gaps, not proofs that
analytic continuation, stopping-time methods or inverse trees are
universally unavailable.
