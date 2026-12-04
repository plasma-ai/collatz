---
name: theory/models_computation/L8427_negative_template_local_descent/_proof
desc: "Virtual fixed points transfer the template-pivot bounds to finite paths; a complete residue test classifies every nondecreasing contracting three-run instance."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:35:00Z
---

# theory/models_computation/L8427_negative_template_local_descent/_proof

***

If x is even, its next row is already below x. Under the
first-crossing hypothesis a word starting in zero must consist of
that one zero, so its endpoint also descends. Hence consider odd x.

Normalize the given word without rotating it: remove empty or
all-zero prefixes, and move leading and trailing zeros from each
remaining prefix into its adjoining connectors. Its first letter is
one, so there are no initial zeros to move cyclically. Each remaining
negative-template prefix starts and ends in one.

Write T_W(X)=(A*X+C)/B, with D=B-A>0. Suppose the actual
positive integer source x has final row y>=x. The positive rational
fixed point

    X=C/D

then satisfies X>=x. At every block boundary i, its formal phase
X_i is at least the corresponding actual integer row x_i, since
every prefix affine map has positive slope. If the matched
negative prefix has length L_i and initial phase -a_i, its actual
pivot is

    t_i=(x_i+a_i)/2^L_i>=1.

Thus the virtual fixed point has real pivots

    t_i^*=(X_i+a_i)/2^L_i>=1.                         (1)

No assertion that X or t_i^* is an integer is made.

## Transfer of the complete length bounds

Every inequality in L8425's analytic and power-gap reductions uses
its pivot integrality only through t_i>=1. Equation (1) supplies
that same lower bound on the virtual cycle. In particular its two
needed estimates are

    z <408*2^(-min L_i),
    z <136*2^(-L)*(1+(3/2)^L_3+(3/2)^(L_2+L_3)),

where z=D/B, L is a largest run length, and the other indices
are read cyclically after that run. The first estimate is used when
all 2^L_i>a_i. Empty padding otherwise supplies a shortest run.

The same L328 comparison therefore gives L<1467, and the exact
power-gap reductions in
[[theory/models_computation/L8425_negative_template_three_run_exclusion/_proof|L8425, Effective tail and Exact reduction to length 55]]
give L_i<=55 and a shortest run of length at most 15 when three
runs are nonempty. These deductions do not need a periodic ordinary
source. Independently, actual nondecrease y>=x and the elementary
per-step multiplier bound give N<=2K, where N=|W| and K=ones(W).

If K>=3, any presentation with fewer than three nonempty runs may
be split at one positions into exactly three. The fragments remain
negative-template prefixes from the corresponding phases. The
normalization and bounds above apply to this refined presentation.

## Complete input-residue check

The 351 normalized prefixes and the necessary three cyclic
positive-pivot inequalities are the same as in L8425. The canonical
enumeration rotates its *virtual fixed-point* presentation to a
shortest prefix and retains both orientations. To recover the
original finite input word, every candidate is then tested at all
three block-boundary rotations. It is not assumed that the actual
integer path can itself be cyclically rotated.

For each such word U, compute its carry C_U and determinant D.
Its ordinary input residue is

    x_0=-C_U*(3^K)^(-1) mod 2^N,

using the least positive representative. All and only possibly
nondecreasing inputs are

    x=x_0+j*2^N,      j>=0,      D*x<=C_U.            (2)

They are followed literally, with every physical parity checked.
There are 7,805,240 canonical prefix triples, 9,162 connector
totals and 4,397,571 oriented guard tests. After deduplicating
words, the nonterminal nondecreasing instances are exactly

| x | U | T_U(x) |
| --- | --- | --- |
| 7 | 11101001 | 8 |
| 9 | 10111010 | 10 |
| 19 | 11001101 | 20 |
| 25 | 10110011 | 26 |

Each has a proper prefix multiplier below one. Each endpoint is
x+1, so the next literal step is (x+1)/2<x. The other survivors
start at one: (10)^j for 3<=j<=6 end at one, and
(10)^(j-1)1 for 3<=j<=6 end at two. They are excluded by x>1.

For K=0,1,2, nondecrease and N<=2K leave only the terminal
instances 10 and 1010 at one. The K=0 case is a strict
halving. For K=1, contraction and N<=2K force 10. For K=2,
they force length four: 1100,1010,1001, whose respective fixed
points are 5/7,1,11/7 and whose least positive guards are 3,1,13.
Thus no additional x>1 survives. With a first crossing, only 10
and 1100 need consideration, and both strictly lower every allowed
x>1.

These complete lists prove both assertions. In particular the
first-crossing assertion concerns the actual final row, while the
second assertion allows the extra even step on the four exceptions.

## Scope

Concatenating any number of first-crossing blocks from the stated
class strictly decreases their successive ordinary starting values
until a terminal value is met. This gives an unbounded concatenation
language, but does not prove that an arbitrary cycle admits such a
decomposition.

The actual-source qualification cannot be dropped. Rational 5/7
and 19/5 close the first-crossing words 1100 and 11100, but
their pivots are below one. Native cousin cycles and different
offsets retain their own maps. Complete controls are shared with
L8425's retained evidence. No denominator clearing supplies an
ordinary unit input for this result.
