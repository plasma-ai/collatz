---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/unit_exclusions
title: "Exact exclusions and their repair boundaries"
desc: "Mechanical and single-valley upward seams fail at unit offset; a complete bounded offset graph excludes pure balanced insertion at every winding."
tags: []
sources: []
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# Exact exclusions and their repair boundaries

***

## Upward seams and the minimum consumer

This is a different consumer from least maximum. To contradict a source
of least nonterminal minimum X, retain its complete word w but start it
at a new ordinary integer Y. Common parity gives Y=X+Qt for integer t.
Since 0<X<Q by
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]],
positivity forces t>=0. The case t=0 gives the original cycle, so a
new one has t>=1. After w, the connector begins at

    Y*=X+At>X+A>3X.

Every retained phase increased. A smaller minimum would have to occur
inside the connector, while its endpoint is Y=X+Qt>Q.

For a mechanical word of length a and b ones, each prefix of each
rotation has at least ib/a-1 ones at length i. If 3^b>2^a, its
prefix multiplier is at least

    (1/3)(3^(b/a)/2)^i>=1/3.

Unit affine constants are nonnegative. Every connector phase is at least
Y*/3>X. Thus the entire expanding mechanical family fails to lower the
minimum, regardless of full-modulus compatibility.

Now consider any rotation of 0^z 1^b. If an internal label q<X
exists, take its minimum. Pure words cannot connect Y*>X to Y>X
through such a minimum. In the other cases q is at the end of the
initial or interior zero run. It is followed by a single block of j
odd steps, possibly followed by trailing zero steps. Let v be the label
at the end of those odd steps. Ordinary integrality gives

    q+1=2^j c,       v+1=3^j c,       c>=1 an integer.

The trailing zeros give Y<=v. Since q and X are integers, q+1<=X.
With alpha=log_2(3),

    Y+1<=v+1=3^j c<=(2^j c)^alpha<=X^alpha<3^k<Q,

contradicting Y>Q. This covers rotations with trailing even steps as
well as those ending in the odd block. Unit injection, the minimum
bound X<2^k and the integer c are essential. An arbitrary interleaved
connector is not excluded by this argument.

The first finite construction test used all distinct rotations of these
two families at expanding types (a,b)=(1,1),(3,2),(19,12),(84,53),
(1054,665), retaining only positive full output denominator. The six
native offset fixtures 235,13,71,149,991,2617 admitted respectively
2317,2317,2314,2318,2318,2318 candidates and no integral output.
The unit exclusions above are analytic; those counts are only tests.

Expansion of the connector is not necessary for an upward seam in
general. At s=9545, source minimum 36271 and word 11100, append
0001111, whose slope is 81/128. The integral output starts at 90895,
has minimum 10295<36271, and maximum 329440>145084, the source
maximum. This separates the minimum and maximum consumers and prevents
an unjustified restriction to expanding connectors.

## Pure balanced insertion at every winding

For a displayed word define E=2k-p. Inserting either terminal pair
10 or 01 preserves E. On q copies of the offset-13 source through
131, E=6q. The complete functional graph on the integers
1,...,2785 has exactly the following native cycles, recorded by
(minimum, maximum, primitive length, odd count):

    (1,8,4,1), (13,26,2,1),
    (211,1688,8,5), (227,1202,8,5), (251,1004,8,5),
    (259,1364,8,5), (283,986,8,5), (287,1148,8,5), (319,842,8,5).

The evidence visits every label below 2786 until it exits or reaches a
previously visited label; this proves completeness of this finite graph,
not a finite period cutoff. The only positive-E primitive outputs have
type (8,5) and E=2. A repeated output with E=6q must repeat 3q times,
so its displayed length is 24q. But R>0 inserted pairs require length
24q+2R. Thus no pure balanced-pair insertion into any positive number
of copies of this source yields a smaller native cycle, at any placement.

This is a nonunit obstruction to that transport rule, not a unit
counterexample. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/window_repairs|long-window replacement]]
changes odd count and source letters and gives an actual descent on
this same source, outside the obstruction's hypotheses.

For a hypothetical unit source, if R inserted pairs interrupt q copies
of its word, the R retained source runs contain qp letters. By
[[theory/models_computation/L9584_single_seam_cycle_descent_exclusion/_index|L9584]],
each run has length at most H=floor(log2(M-1)); hence qp<=RH.
Since H<p, necessarily R>q. This is a necessary cost, not existence.
If such a positive output exists, its minimum obeys

    X'<(qk+R)/(3R log(4/3))
       <=((k/p)H+1)/(3 log(4/3)).

Indeed its log contraction is q log(Q/A)+R log(4/3), while product
closure bounds this by (qk+R)/(3X'). The inequality supplies no
integers satisfying the insertion equations.

## Exact shared-run equations

For possible simultaneous insertions, let a retained source arc of length
L and odd count kappa run from u to v. Write its output start as
u-2^L t, so its endpoint is v-3^kappa t. Follow it by r terminal
blocks with center c=1 for 10, or c=2 for 01. If the next retained
source arc begins at v with output v-2^(L_next)t_next, closure requires

    4^r 2^(L_next)t_next
       =3^(r+kappa)t+(4^r-3^r)(v-c).

The equation follows from the affine block map
c+(3/4)^r(x-c). It retains the exact integer quotients and phase
labels; arbitrary solutions must still meet all caps and the whole
cyclic modulus. No simultaneous integer solution theorem is supplied.

## Other failed premises

Reversal does not preserve the ordinary source conductor. For
w=000100101, p=9,k=3,D=485, its numerator is B=520 while the
reverse has B=53. The least positive offset clearing the denominator is
97 for w and 485 for its reverse. Thus a native integer source at
offset 97 reverses to rational labels.

Transposing finite binary rows does not by itself produce a native orbit.
For the offset-13 source through 131, the first transposed columns are
749519,8763367,12844084. The required next value after 749519 is
1124285, not 8763367, and the columns exceed the old maximum.

If c_w(L) counts distinct length-L factors of a source with primitive
period P and labels in [X,M], common parity gives the valid count

    P<=c_w(L)(floor((M-X)/2^L)+1).

It is false with an arbitrary displayed period in place of P: the
terminal presentation 1010 has displayed length 4, X=1,M=2, and
at L=1 the right side is 2. Repeat presentations cannot purchase new
primitive labels.

These failures leave the full-modulus window and bounded-quotient
construction live. Reopening the upward route would require a tested
interleaved connector with complete ordinary closure and a minimum
below X, not another mechanical-word census.
