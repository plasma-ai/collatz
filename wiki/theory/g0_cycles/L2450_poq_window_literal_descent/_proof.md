---
name: theory/g0_cycles/L2450_poq_window_literal_descent/_proof
desc: "Three exact rows, disjoint cyclic parsing, conductor transfer and strict primitive exit descent."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2450_poq_window_literal_descent/_proof

***

For a positive exponent word w of length K and sum A, put

    N(w)=sum_(i=0)^(K-1) 3^(K-1-i)2^(a_0+...+a_(i-1)),
    Delta(w)=2^A-3^K,  f_w(x)=(3^K x+N(w))/2^A.

Concatenation is chronological: f_(uv)=f_v composed with f_u.
For H(x)=(37x+65)/24 and words s,t with equal length and sum,
the identity H f_s=f_t H is equivalent to

    24 N(t)=37 N(s)+65 Delta(s).                         (1)

The entire dictionary is the following.

| Source | Target | K,A | N(source),Delta | N(target) | Exit saving |
| --- | --- | --- | --- | --- | --- |
| P | (1,2) | 2,3 | 5,-1 | 5 | 0 |
| Q | (3,1,1) | 3,5 | 23,5 | 49 | 1 |
| P O Q | (1,1,1,2,3,1) | 6,9 | 989,-217 | 937 | 1 |

Every row satisfies (1), and every target exponent is positive.
No unlisted carry or residue branch is suppressed.

## Complete source turn

Mark the P O Q triple centered at every O in the cyclic block coding.
Two such triples cannot intersect: their centers are different O blocks,
and a shared noncentral block would have to be both P and Q. Every
unmarked block is P or Q. The marked triples and these singleton blocks
therefore partition the entire source circle. This also works for one
triple crossing the chosen cut; choose a cut at a partition boundary.

Apply the table to all parts. Each Q belongs either to a singleton Q
or to exactly one marked triple. Each contributes one exit saving;
the remaining P blocks contribute none. Thus the complete target t has
the source's K,A and precisely #Q fewer exits. Composition of all rows
gives

    24 N(t)=37 N(w)+65 Delta,  Delta=2^A-3^K.             (2)

## Every target vertex is ordinary

The source is one positive ordinary cycle, so Delta>0 and Delta
divides N(w). Also gcd(Delta,6)=1. Since N(t) is an integer, (2)
implies Delta divides N(t). Its fixed point N(t)/Delta is positive.

For a rotation t_i of t, let n_i=N(t_i), and let a_i be its first
letter. The cyclic numerator identity is

    2^a_i n_(i+1)=3n_i+Delta.

Starting with Delta dividing n_0, this identity and coprimality with
two imply Delta dividing every n_i. Every n_i is positive and odd,
as follows from the numerator formula and positive exponents. Hence
every target phase n_i/Delta is a positive odd integer. The displayed
cyclic equations then make a_i its exact valuation. This proves
integrality and literal compatibility of all inserted target vertices.

The source presentation is primitive by hypothesis. Passing from the
target presentation to its primitive root can only reduce its exit
count. The saving is strictly positive because #Q>=1. Every source
block has A<2K, and the same inequality holds for the complete target.
A presentation of the trivial odd cycle has every exponent two and
A=2K, so the target is nontrivial.

## Controls and scope

This is a conditional descent from one ordinary closed source, not
an existence statement for an integer cycle. Formal identities alone
do not make an arbitrary ordinary open window's H-image integral:
P is literal at 11, whereas H(11)=59/3. Closed-source divisibility
is the extra input in (2).

For 3x-1 the identities conjugate by negation, with H_-(x)=(37x-65)/24.
The positive cycle through five has word P and no Q; the cycle through
seventeen has an exponent four and no permitted coding. Neither is
excluded. For multiplier five, the proposed P identity already fails:
its source numerator is seven, Delta is -17, and the right side of
(1), divided by 24, is -141/4 rather than seven. The positive cycles
through thirteen and seventeen remain literal comparison controls.
Any whole-target exclusion still needs complete source coverage and
the positive 3x+1 base case; these identities alone provide neither.

No ordering of nested returns, distinct normalized vertices, maximum
height bound or bounded coalescence of open paths is assumed.
