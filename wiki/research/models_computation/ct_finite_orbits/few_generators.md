---
name: research/models_computation/ct_finite_orbits/few_generators
title: Routes toward three class transpositions
desc: |
  A three-generator graph family, restrictions on arithmetic ports, and a
  finite-space construction. Two fixed oriented translations cannot provide
  its undecidable endpoint event; four-generator affine alternatives remain.
tags: []
sources: []
created: 2026-11-04T00:00:00Z
updated: 2026-12-16T17:05:30Z
---

# Routes toward three class transpositions

***

The target is the three-generator finite-orbit question in
[[problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|Kourovka
18.47(a)]]. The
[[research/models_computation/ct_finite_orbits/five_generators/_index|five-generator
construction]] supplies an upper bound; the
[[research/models_computation/ct_finite_orbits/two_generators|two-generator
procedure]] supplies the lower cases. The constructions and limitations below
are author-recorded. They do not decide any intervening generator count.

A separate
[[research/models_computation/ct_finite_orbits/seven_generators|seven-generator
attack]] changes the floor-mask interpreter itself. Its finite carry quotient
and modified reset retain precise guard obligations; explicit counterexamples
show why forgetting those guards does not save a generator.

## A sufficient three-generator family

Fix coprime p,q>1 and canonical residue classes r(d),s(e). On Z put the
undirected edge families

    H: pt <-> qt,
    F: r+dt <-> s+et.

The first family has only finite components. For a nonzero integer, strip
its maximal whole powers of p and q to obtain a signed residual u. Its
component is

    u p^(N-j) q^j,     0<=j<=N,

for one fixed total exponent N. Partial factors of composite p or q may
remain in u; they do not affect this description. Zero is an isolated loop.

The three individual CTs

    J=tau_{0(2),1(2)},
    A=tau_{0(2p),1(2q)},
    B=tau_{(2r)(2d),(1+2s)(2e)}

lift exactly H and F after J's pairs are contracted. Therefore an effective
undecidability reduction into this six-parameter graph family would settle
the original question. This is a sufficient family, not a normal form for
all triples. Its advantage is that the helper components are explicit finite
chains; only the way F joins those chains remains to be understood.

The
[[research/models_computation/ct_finite_orbits/four_thirds|4/3 instance]] has
p=3,q=4,r=2,d=3,s=3,e=4. Its all-integer finiteness is exactly a published
positive-integer termination conjecture. It supplies a concrete unsolved case
within this family, rather than an undecidability reduction.

## Arithmetic progressions cannot select arbitrary helper positions

For a fixed chain x_j=u p^(N-j)q^j and any arithmetic progression a(m), the
indices j with x_j in a(m) form an interval intersected with one residue
class, or a singleton, or the empty set.

To prove this, factor m into prime powers. At a prime l dividing p, the
valuation of x_j is v_l(u)+(N-j)v_l(p). A zero residue modulo l^c gives a
one-sided bound on j. A nonzero residue fixes the valuation below c, hence
at most one index; check that index against the remaining congruences. The
primes dividing q give the corresponding bounds in the other direction.

If no exact index has been forced, the conditions so far give an interval.
For the remaining factor m0 coprime to pq, multiplication by q/p is a
permutation modulo m0. The orbit of u p^N under that permutation meets the
specified residue at either no times or one residue class of times, modulo
its orbit length. This remains true when u is not a unit modulo m0 and when
u is negative. Intersecting these conditions proves the assertion.

Thus enlarging a guard modulus does not let one select, for example,
positions 0,1,3 while rejecting position 2. A proposed arbitrary program-table
lookup along a helper chain fails at this step. The affine offset in F can
still change the residual u and introduce new prime factors. A computational
construction using that change is the unresolved link; the port lemma does
not exclude it.

## A finite-space alternative to the time-budget construction

Let f be a deterministic partial program on a finite control set and r
nonnegative counters, with finitely many guarded constant translations.
Suppose a is a prescribed configuration and b a prescribed terminal
configuration. Reaching b from a is the event to encode.

Add a nonnegative reservoir Z. Replace a work update delta by

    (c,Z) -> (c+delta,Z-sum(delta)),

with the additional lower guard needed to keep Z nonnegative. Every core
edge preserves B=sum(c)+Z, and each fixed-B graph is finite. Finite control
can alternatively be represented by bounded coordinates included in this
sum, provided their updates and guards are correctly realized.

Write |a|,|b| for the work-counter sums at the endpoints. The single connector

    (b,Z) -> (a,Z+1+|b|-|a|)

joins b at budget B to a at budget B+1, whenever its target is nonnegative.
Its endpoint tests and lower guard are one conjunction of exact values and
lower bounds.

Every component of this enlarged graph is finite if and only if a does not
reach b under f. Indeed, a weak component of a finite deterministic partial
functional graph has a unique directed cycle or terminal. Since b is
terminal, a and b can share a budgeted core component only if the budgeted
forward run from a reaches b, which would also be a valid unbudgeted run.
Under nonreachability, no core component meets both connector endpoint types.
After core components are contracted, each component therefore crosses at
most one pair of adjacent budgets. It is finite.

Conversely, if a reaches b, let M be the largest counter sum along that
finite run. Every budget B>=M realizes the run. A connector to the next
budget followed by another core path can then be repeated indefinitely.
This gives an infinite component. If a=b, the connectors themselves give
the same conclusion. Missing endpoints at the smallest budgets are harmless.

Under the sparse compiler's distinct nonidentity branch conditions, m core
branches need m+2 CTs: one per branch, the connector and the parity bridge.
This removes one interface letter and avoids an independent elapsed-time
coordinate. It does not by itself reduce the number of interpreter branches.

### Why two fixed oriented updates are insufficient

Suppose the core has just two fixed counter-update vectors v,w, with
finite control and guards built from exact values, linear inequalities
and congruences. It uses v and w only in their specified orientations.
Reachability between fixed configurations a,b is decidable.

If v,w are linearly independent over Q, the occurrence counts i,j must
satisfy b-a=iv+jw. Compute the unique rational solution. If it is not
nonnegative integral, reject; otherwise enumerate the finitely many
words of length i+j and their finite-control choices, checking every
guard. This case even allows arbitrary computable guards.

If the span has dimension one, write configurations on the reachable
line as a+tu for a primitive integer vector u. Both updates change t
by fixed amounts. Each guard becomes a Boolean combination of linear
inequalities and congruences in t, so is periodic on each tail outside
an effectively computable finite interval. Store the sign, residue and
finite middle interval in finite control, and represent distance along
a tail by a unary stack. Fixed jumps become finitely many unit steps
through private control states. The result is a pushdown reachability
problem, decidable by finite context-free grammar saturation. The
zero-dimensional case has only finite control.

Thus the proposed m+2=4 construction cannot get its undecidable source
event from this particular two-update core. This conclusion does not
cover state-dependent reversal of the same letter, nonzero affine
offsets in the integer encoding, or other source interfaces.

## Exponent congruences and the remaining controller

One possible finite-control encoding is

    K=hX+a_s,    L=hY+b_s,

where distinct pairs (a_s,b_s) modulo h encode the states of a two-counter
program. A positive test is a lower bound, and a zero test is an exact
exponent value. Updates have fixed exponent translations.

An exponent congruence can be tested on the integer payload: choose an
auxiliary prime ell with h dividing ell-1 and an element g of order h;
make one encoding base equal g modulo ell and all other bases equal one.
Then, on residual labels u=1 modulo ell, the condition K=a modulo h is the
single congruence payload=g^a modulo ell. CRT combines such tests.

Arbitrary residual labels need not pass the same exponent tests. They can
be controlled at the connector: make the reservoir base one modulo every
auxiliary prime, and require the connector payload to have the residues of
its fixed work endpoint b. This forces u=1 modulo those primes on every
component containing a connector. Other residual components have no
connector and stay inside a finite budget. Sparse exact tests on the good
residual sectors can delete edges but cannot add incorrect counter values;
the residual-one sector retains the full intended graph.

These observations supply an all-integer interface, conditional on a valid
small controller. A single congruence selects a coset of exponent residues,
not an arbitrary set of states. The missing object is a universal controller
with only a few fixed translations, each selected by one progression, and
with no unintended paths between its designated endpoints. Free transfers
between counter coordinates do not meet that requirement.

## What the direct compression attempts leave unresolved

The nine-branch interpreter's two remainder-update branches can be merged
algebraically by storing dQ+V. Its applicability test then asks for a nonzero
residue modulo d, which is a union of classes. Counting that union as one
CT would lose the required generator unit.

Reset and restoration admit coordinates that merge their update vectors,
but their phase boundaries become equalities between variable counters.
No single-progression realization of those equality guards is supplied.
These attempted identifications do not reduce that interpreter's nine
branches. The
[[research/models_computation/ct_finite_orbits/nine_generators|ceiling-mask
interpreter]] instead removes the failed-bit branch by changing the program
encoding and using a reserve to bound malformed components.

The next construction must preserve guards as well as updates. The
[[research/models_computation/ct_finite_orbits/four_generators|four-generator
affine families]] use offsets to change the residual data: two maps join
the endpoints of finite chains, or one map joins opposite corners of
finite rectangles. Their exact quotient formulas and growth argument
remove several graph-interface obligations. The attempted word encodings
fail at explicit offset or marker equations, and the universal forward
simulation remains open. These small-generator constructions do not improve
the five-generator uniform-halting bound.

Two further constructions attack that word-encoding step. The
[[research/models_computation/ct_finite_orbits/coupled_headers|four-generator
coupled headers]] retain the geometric offset as digit history and give a
closed mixed-base instruction. The
[[research/models_computation/ct_finite_orbits/two_sheet_program|three-generator
two-sheet program]] uses finite helper components of unbounded sizes to
produce four guarded instructions, including data-dependent state changes.
Its proposed delimiter deletion fails by a fixed nonzero discrepancy on
valid source words. A source compiler must therefore interpret the retained
history or change it through proved microsteps; treating the converted
digits as an ordinary binary appendant does not implement that compiler.
