---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/algebraic_companions
title: "Algebraic companions and the pointwise height boundary"
desc: "Nonlinear first failure, a resultant-height identity test, and actual asynchronous calibration."
tags: []
sources: []
created: 2026-10-26T21:05:28Z
updated: 2026-10-26T21:05:28Z
---

# Algebraic companions and the pointwise height boundary

***

## Nonlinear compression and its first even transition

The source-descent route seeks one ordinary integer 0<m<n for the least
hypothetical divergent H2 source n. The known small maps are affine.
Changing both the profile and the clock suggests trying nonlinear maps:

~~~text
R(x)=(x+1)^2-1,
R(T_1(x))=T_11(R(x)).
~~~


The inverse curve X+1=(Y+1)^2 would compress two input odd steps into
one output odd step and would decrease an original square source.
This is an exact identity, so synchronous rational rigidity alone is not
a reason to reject the idea.

It fails at its first even transition. Write

~~~text
P(X,Y)=X-Y^2-2Y,
Q(X,Y)=4 P(X/4,Y/2)=X-Y^2-4Y.
~~~


Their resultant in Y is -4X. Thus the input word 00 and output word 0
cannot preserve the curve at any positive input. More explicitly, if
x=m(m+2), y=m, the relation holds through every compression 11->1
while y is odd. The first even y is positive; then x is divisible by
eight, and after 00->0 the new states satisfy

~~~text
y_new(y_new+2)-x_new=y/2>0.
~~~


Every positive m has a finite initial odd run. This is an original-source
failure, not merely a formal full-language obstruction. The checker uses
all m from 1 through 256. Its universal statement is the calculation above.

There is also a direct group test. The input loops 11 and 00 have affine
commutator translation 15/16, while output loops 1 and 0 have translation
1/4. A common algebraic curve would have to be a line of slope 4/15;
the odd loop then has slope residual 1/5, so that line is impossible.

## A quantitative extension beyond a finite word alphabet

An infinite family of possible excursion words removes the automatic
infinite-root argument for each edge. There is a useful replacement when
the words are short relative to the current integer height.

Suppose the finite irreducible defining polynomials have integer
coefficients, total degree at most D>=1 and coefficient l1 norm at most
H>=1. For one actual input/output word pair of lengths L_i>=1,L_o>=0,
put ell=L_i+L_o. Clearing denominators in

~~~text
P_s'(F_u(X),F_v(Y))
~~~


by 2^(D ell) gives an integer polynomial of coefficient l1 norm at most
B=H 6^(D ell). Indeed 0<=C_w<=3^|w|-2^|w|, and each transformed
monomial has coefficient norm at most 2^D 3^(D ell)<=6^(D ell).

The resultant in Y of this polynomial and P_s has norm at most

~~~text
K=(2D)! B^(2D),
~~~


by its Sylvester determinant: at most (2D)! terms, at most 2D factors
per term, and coefficient l1 norm is submultiplicative. If the two
curves are distinct this is a nonzero integer polynomial in X. Every
root has absolute value at most 1+K, by the elementary root bound.
Thus an actual transition with

~~~text
x_(t_j) > 1+(2D)! [H 6^(D(L_i+L_o))]^(2D)            (Q)
~~~


must be an exact curve identity.

Consequently, if x_(t_j)->infinity and L_i+L_o=o(log x_(t_j)), every
sufficiently late transition is an identity even though the edge words
need not belong to a finite set. Finitely many recurrent curve states
and the same return-loop argument again force rational affine lines.
The clock/count potentials are still bounded at the cuts.

This extension does NOT automatically transfer H2: the gaps between cuts
can now be unbounded, and the synchronization construction need not give
a finite affine list at intermediate times. That interior-excursion
condition is an exact remaining gap, not hidden in (Q).

If instead edge identities are part of the construction from the start,
the affine classification needs no word-length bound at all. It is only
the extraction of identities from pointwise coincidences that uses the
finite alphabet or (Q).

The algebraic escape is therefore precisely located. A nonlinear
finite-curve construction on a divergent input must have genuinely
pointwise transitions of length comparable to log x at infinitely many
cuts, or abandon a fixed finite collection of curves. Merely increasing
the degree, allowing roots, or varying the clocks does not supply the
missing original-source operation within the classified domain.

## Actual asynchronous calibration

The existing depth-{2,3} operation gives a literal test with different
clocks. At current depth 2 use H_2=(17x-75)/32; at depth 3 use
H_3=(51x-133)/64, the first odd iterate of the B_3 map. Input blocks
are 110 and 1110. The output block is 110 when the next depth is 2,
and 0111 when it is 3. Direct coefficient comparison verifies all four
edges. Clock and count potentials are h_2=k_2=0 and h_3=k_3=1.

The checker tests 256 finite ordinary histories, 2048 edges, including
1024 unequal-clock edges, with the original smaller source kept fixed.
The two additional depth-2 blocks in every seed supply the required
lookahead divisions. These are varying finite seeds; the infinite
conditional theorem is not inferred from them.

The recurrent-curve argument and the finite-clock H2 consumer are proved in [[theory/g2_divergence/L4556_finite_algebraic_asynchronous_companions/_index|L4556]]. The short-word identity bound above extends the classification, but leaves interior H2 control open for unbounded gaps between cuts.
