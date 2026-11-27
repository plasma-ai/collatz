---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/coefficient_repairs
title: "Rational coefficient repairs and restricted languages"
desc: "One-counter closure, rational-graph rigidity, spaced formal tapes and finite block-machine tests delimit exact affine supplier attempts."
tags: []
sources: []
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:15:00Z
---

# Rational coefficient repairs and restricted languages

***

The original-source obligations are in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/_index|the supplier sketch]].

## A word-complete formal H2 tape

Enumerate the nonempty binary words w_i in length order, so |w_i|<=i.
Concatenate

    1110 (110)^(i^2+2) w_i 0,       i=1,2,...

Every binary word occurs. At the first bit of every displayed block the
depth is three. Filler depths are at most three. A run inside w_j has
depth at most |w_j| and begins at least 4+3(j^2+2) positions after
its own block's anchor. Thus its score from that anchor, or from any
earlier anchor, is at most nine. All displayed anchors are pd of depth
three. Arbitrary powers of every word occur since the enumeration
includes them.

This is a formal tape, not an asserted ordinary positive integer orbit.
The exact finite test checks all words through length five: 62 anchors,
245065 bits, each with finite envelope nine. The proof gives the future
bound independently of that finite check. Universal words occur in a
zero-density set of inserted regions. Hence H2 plus word-completeness
does not justify a positive frequency for any chosen word, or recurrence
inside a selected finite coefficient layer.

## One intercept per slope

For normalized states A>0 a rational 2-adic unit, B a rational 2-adic
integer, an input bit e forces

    delta=(e+B) mod 2,
    A'=3^(delta-e) A,
    B'=(3^delta B+delta-A'e)/2.                  (N)

A proposed counter family A_k=A_0 3^k with exactly one B per slope,
closed under both e=0 and e=1, contains only (A,B)=(1,0).
No boundedness or polynomial-growth condition on B is needed.

**Proof.** If B is even, both successors have the same slope A.
Uniqueness of B at that slope forces B/2=B, hence B=0; the
one successor then forces (1-A)/2=0. Thus every nonidentity state
has odd B.

At an odd state, input zero goes to slope 3A and input one to A/3.
If both neighboring states are nonidentity, their intercepts are odd.
The words 01 and 10 therefore return to the same slope A and hence
the same intercept B. Their intercept equations are

    B=(3B+1-2A)/4,    B=(3B+2-A)/4.

Subtracting gives A=-1, contrary to A>0. If one neighbor is the
identity, follow the other direction away from it. The resulting
nonidentity state has two nonidentity neighbors, which gives the
same contradiction. Closure therefore leaves only the identity.

For the controls replace 3 by Q and 1 by c. The two return
equations are

    4B=QB+c-2cA,    4B=QB+2c-cA,

again forcing A=-1. Even B still forces the identity because c!=0.
The exact first test checks both identity boundary preimages for all
three maps.

This is a complete-family statement. A partial counter path on one
actual future is not automatically closed under both letters merely
because that future is word-complete. One can instead allow
several intercept formulas and exploit word-completeness directly.

## A direct proof for finitely many rational graphs

**Proposition F (author-recorded).** Fix finitely many
rational functions R_j in Q(X), and put

    Gamma = union_j {(A,B): A>0 is a rational 2-adic unit,
                     B=R_j(A) is a rational 2-adic integer}.

Exclude poles of R_j. Let a path in Gamma obey (N) at every step.
If its input tape is word-complete, the path hits (1,0) and thereafter
stays there. In an actual synchronous affine transport this is a
literal merger. The slopes, intercepts, denominators and number of
visited states may be unbounded.

The same statement holds for 3x-1 and 5x+1 with their normalized
rules. It is not a classification of arbitrary pointwise affine
relations, growing lists of formulas, or arbitrary infinite palettes.

### Generic images of a rational graph

Use Q in {3,5} and c in {1,-1}. On a specified input/output parity
pair e,delta, let Z=A'=Q^(delta-e) A. The image of B=R(A) is

    R'(Z)=[Q^delta R(Q^(e-delta) Z)+c delta-c e Z]/2.  (6.1)

Call a graph transition generic if this rational function is
identically one of the R_j. Otherwise its intersections with each
target graph have only finitely many A values. There are finitely
many graphs and parity pairs, so all nongeneric transitions inside
Gamma start in one finite exceptional set E of rational points.

There is a word U that cannot be followed entirely by generic
transitions, from any graph:

* If R has polynomial part of degree d>=2, its leading coefficient
  a changes to a Q^(d e-(d-1)delta)/2. Its 2-adic valuation decreases
  by one at every generic step; d is preserved.
* If its polynomial part has degree at most one but its proper
  rational part is nonzero, write the first term at infinity as
  a Z^(-h), h>=1. Its coefficient changes to
  a Q^(delta+h(delta-e))/2. Again its 2-adic valuation decreases by
  one at every generic step, and h is preserved.

Thus a generic path through non-affine rational functions has
uniformly bounded length: there are only finitely many relevant
coefficient valuations. Such an image never becomes affine.

For an affine R(A)=r A+s, formula (6.1) gives

    r'=(Q^e r-c e)/2,    s'=(Q^delta s+c delta)/2.  (6.2)

The finite r graph is deterministic in e. It has no nonempty complete
closed subset: closure under r->r/2 makes every member zero, whereas
input one sends zero to -c/2. A finite killing word V for this
partial graph exists by successively eliminating possible starts.
Prepend enough zeros to V to exceed every non-affine generic path
length. The resulting U kills generic paths of both kinds.

Consequently any path remaining in Gamma while reading U visits E.
At U's end it lies in a finite set F: images of the points of E under
the finitely many suffixes of U.

### A complete family inside Gamma is only the identity

Suppose P is a nonempty subset of Gamma closed under both successors.
If infinitely many of its points lie on one rational graph, infinitely
many distinct A occur there. For either input e, split by delta and
target graph. One part is infinite, so its graph image in (6.1) is
generic and the target graph also contains infinitely many P points.

An infinite non-affine graph would therefore produce infinitely many
generic steps with strictly descending coefficient valuations in a
finite list, impossible. Among infinite affine graphs, their finite
r list would be closed under both transformations (6.2), also
impossible. Thus P is finite.

For a finite P, a greatest real slope state must have even B, or
input zero would increase A. Its zero successors keep that greatest
slope and repeatedly halve B, so B=0. Its one successor has the same
slope and intercept c(1-A)/2, which must also be zero. Hence the
greatest slope is one. The analogous least-slope argument uses input
one at odd B and also gives slope one. Every B is then even and
finite halving forces B=0. Therefore P={(1,0)}.

It follows that every nonidentity point of Gamma has some finite word
whose path either leaves Gamma or reaches the identity. Otherwise
its entire successor orbit would be a forbidden complete family.

### Eliminate the finite exceptional bank

Start with F minus the identity. Choose one surviving point and
append a word taking it out of Gamma or to the identity. Apply that
word to every survivor; remove all that leave or hit the identity.
Determinism cannot restore an eliminated start. At most |F| such
extensions produce a word W that eliminates every possible
nonidentity start in F.

The concatenation UW cannot occur on a path that stays in Gamma and
never reaches the identity. A word-complete tape contains UW.
This contradiction proves Proposition F.

### Concrete first test, with exact exceptional intersections

For the cover

    B=0,   B=A-1,   B=A^2,   B=-1/(A+2),

the program computes rational graph intersections, filters actual
2-adic parity transitions, and constructs the finite bank above.
For 3x+1:

    U=010,
    E={(1/3,1/9),(3/7,9/49),(1,-1/3),(1,0),(1,1)},
    F without identity={(1/9,0),(1,1),(3,0),(3,2)},
    W=10,  so UW=01010.

It also constructs UW=011 for both controls, with their own
exceptional sets. In each map 215 distinct sampled rational start states
leave the cover or reach the identity on that word. The theorem is
the argument above; the sample is only a first test. All rational
exceptional intersections used by this concrete construction are
computed exactly, not sampled.

**Post-mortem.** Finite polynomial formulas fail by the same argument,
and rational denominators do not repair them. A nonmerging exact
word-complete construction must leave every such fixed finite
rational cover, use a different clock normalization not satisfying
these hypotheses, or use pointwise nonexact transitions. This
statement places no bound on arbitrary infinite formulas and makes
no claim that a price-paying merger cannot be constructed.

## The third-depth test

The recurrent 13-unit D23 machine has boundary states

    (A,B)=(13/9,-25/9), (13/27,-34/27).

Applying (N) exactly to 1^d0 for every d=1,...,12 preserves both
states as a closed set only for d=2,3. At d=4 both images are
(13/81,-34/81), outside this boundary set, with output words 01001
and 11001 respectively.
This is a failure of that two-state repair, not an all-height,
all-state theorem for three-depth languages. The all-machine three-depth classification remains open. Its finite census
does not establish measure-zero coverage of all possible ordinary
H2 tails.

## A local half-source failure

At any candidate minimum n=3 mod4, the ordinary integer

    m=(n-1)/2

has u(m)=u(n), d(m)=d(n)-1 and hence pays the stable order with no
ternary guard. After the first input step, with output still at m,

    m=(T(n)-2)/3.

It starts an exact synchronous normalized path at
(A,B)=(1/3,-2/3), with output time one behind input time. At this
point B+1-A=0, not the negative strip needed by L4512; the first
common even step makes that gap positive. Thus its formal source
payment alone gives no divergence consumer.

A naive uniform pointwise depth transfer also fails. For every odd
R>=3, take

    m=(2^(R+2)-5)/3,   n=2m+1.

Both are ordinary integers, d(n)=2 and d(m)=1, but

    T^2(m)=2^R-1,          d(T^2(m))=R,
    T^2(n)=3*2^(R+1)-4,   d(T^2(n))=0.

No fixed additive depth bound works from this local source relation.
The global minimum premise is not met by these witnesses:

    T^4(n)=3*2^(R-1)-1

has odd part three, smaller than u(n)=(2^(R+1)-1)/3.
Accordingly the test does not refute a minimum-conditioned transfer
theorem. It identifies precisely what such a theorem would need to
use: the global minimum, beyond n=3 mod4 and the paid source formula.
No new output-selection mechanism or invariant doing that was found.
This is not presented as progress on the full supplier merely because
the source formula is simple.

## Positive block closures and census limits

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/evidence/_index|replay]] retains positive finite closure
witnesses for the block alphabets {110,1110}, {110,11110},
{10,110}, {110,100} and {1110,11110}. A closure from a
starting state may include transient states; these are not a census
of recurrent components. The last alphabet has an expanding example
with slopes 103/81 and 103/27. Closure need not contract or pay the
original source. A state or height cutoff supplies no nonexistence
theorem when exceeded. No classification of all three-depth machines
or measure-zero theorem is asserted.

[[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_index|L4539 extends rational-cover rigidity to finite nonvertical algebraic covers]].
The [[theory/g2_divergence/L4540_depth_deletion_minimum_prefix/_index|finite minimum-history family]]
tests the additional minimum premise beyond the local half-source
example. Both leave source-dependent whole-future constructions open.
