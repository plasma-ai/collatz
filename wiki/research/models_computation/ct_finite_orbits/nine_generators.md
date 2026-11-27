---
name: research/models_computation/ct_finite_orbits/nine_generators
title: Nine class transpositions from uniform halting
desc: |
  Eight interpreter branches and one parity bridge give Pi^0_2-completeness
  for every fixed generator count at least nine. A reserve counter bounds
  malformed components while ceiling division removes the failed-bit branch.
tags: []
sources: []
created: 2026-11-04T00:00:00Z
updated: 2026-11-04T00:00:00Z
---

# Nine class transpositions from uniform halting

***

## Statement and source problem

For every fixed k>=9, deciding whether k given distinct individual canonical
class transpositions have only finite group orbits on Z is Pi^0_2-complete
under computable many-one reductions. A canonical transposition swaps a+mt
with b+nt for every integer t, where m,n>0, 0<=a<m, 0<=b<n, and the two
residue classes are disjoint. Orbit sizes need not have a common bound.

The external premise is Endrullis, Grabmayer and Hendriks, *Complexity of
Fractran and Productivity*, arXiv:0903.4366v3, Theorem 2.2: uniform halting
of finite ordered FRACTRAN programs on all positive integer inputs is
Pi^0_2-complete. The
[[../library/endrullis_grabmayer_hendriks_2009_fractran_productivity/_index|source
card]] identifies the exact theorem and version. The argument below proves
the reduction, including all malformed counter states and signed integer
payloads, rather than assuming a prescribed valid initial configuration.

The interpreter uses ceiling division of its binary program. This allows an
unsuccessful one-bit test to enter the same copy loop as a zero-bit test.
Two redundant counters express that loop's guard using only exact values
and lower bounds. Their inconsistent sectors may be nondeterministic; a
nonnegative reserve bounds every component in those sectors. The reserve
uses the existing branches and adds no transposition.

## Source constants

Let f_1,...,f_s be the original list, and let d be a common positive
denominator, taking d=1 for an empty list. Independently choose positive
integers C_i=1+d t_i so that

    1 < C_1 f_1 < ... < C_s f_s.

This is effective: each arithmetic sequence (1+d t)f_i is unbounded.
Replacing f_i by C_i f_i preserves the entire sequence of selected indices
on every positive input. Indeed, after any number of steps the transformed
value is the original value times a product of the C_i already used. That
product is coprime to d, so it preserves every divisibility test by a
reduced denominator. Induction proves both the selected-index statement and
the value relation. Uniform halting is therefore equivalent, with no
restriction on initial factors or extra clearing fraction.

Write C_i f_i=m_i/d, so the integer numerators are strictly increasing and
all exceed d.
Put `r_i=m_i-d>=1`, choose `H>=max_i r_i+2` (take H>=2 for an empty list), and
set

    M=2^H-sum_i 2^r_i.

Then M is even, M>=4, `2^(H-1)<M<=(2^H)`, and H is `bit_length(M-1)`.
For `Y_r=ceil(M/2^r)`, its parity at each r<H is one exactly when r is one of
the r_i. This follows from `Y_r-1=floor((M-1)/2^r)`: the bits of M-1 are the
complement of the genuine instruction positions below H. At r=H, Y_H=1;
that last value is a halting sentinel, independent of the remainder.

Let

    a=4H(M+1),       L=a(d+1).

## Counters and exact table

Use nonnegative counters D,Y,Z,W,Q,U,V,B,K,E,T. The intended invariants are

    I=B+Y=M,
    J=K+Y-W-V=M,
    R=U+V=d-1.

T increases by one in every row. E is a reserve. Its changes below make the
sum of all eleven counters constant, except at `grow`, where that sum rises
by L+1. All omitted coordinates are unchanged. A row is enabled only when
all its listed conditions hold.

| name | guard | update, apart from T+1 |
| --- | --- | --- |
| halve | W=0, Y>=2, E>=4 | Y-2, Z+1, B+2, K+2, E-4 |
| scan | B>=M-1, K>=M, Z>=1, D>=1, U>=1, E>=4 | D-1, W+1, Q+1, U-1, V+1, K+2, E-4 |
| wrap | B>=M-1, K>=M, Z>=1, D>=1, U=0, V=d-1, K>=max(0,d-2), E>=max(0,5-d) | D-1, W+1, Q+2, U+(d-1), V-(d-1), K+(2-d), E+(d-5) |
| mask | D=0, W>=1, Z>=1, B>=1, K>=1 | Y+1, Z-1, B-1, K-1, E+1 |
| restore | Z=0, W>=1, Q>=1, K>=1 | D+1, W-1, Q-1, K-1, E+1 |
| grow | W=0, Y=1, V=0, U=d-1, B=K=M-1, Z>=1, Q>=1, D>=1 | D+1, Q-1, E+L |
| clear | W=0, Y=1, V=0, U=d-1, B=K=M-1, Q=0, Z>=2, D>=1 | Z-1 |
| restart | W=0, Y=1, V=0, U=d-1, B=K=M-1, Q=0, Z=1, D>=1 | Y+(M-1), Z-1, B-(M-1), K-(M-1), E+(M-1) |

Repeated lower bounds in `wrap` mean their maximum. Every decrement is
justified by an explicit guard. All three invariants I,J,R are preserved by
every row, whether or not their values are the intended ones.

## Correct-invariant sector

Assume I=J=M and R=d-1. Then B>=M-1 means Y<=1, and K>=M means W+V>=Y.
These identities make the rows disjoint: `halve` requires Y>=2 and W=0;
`scan`/`wrap` require Y<=1 and D>=1; `mask` has D=0,W>=1,Z>=1;
`restore` has Z=0,W>=1; and `grow`/`clear`/`restart` have W=0,Y=1,V=0,
so K=M-1 and neither scan row applies. The two scan rows are separated by U.
The last three are separated by Q and Z.

A canonical start for positive input N has

    D=N, Y=M, Z=W=Q=V=B=K=0, U=d-1,

with arbitrary nonnegative T and sufficient E. At candidate r, before
halving, the work counters satisfy

    Y=ceil(M/2^r), Z=W=0, D=N,
    q=floor((d+r)N/d), Q=q-N,
    V=(d+r)N mod d, U=d-1-V.

Halving leaves epsilon=Y mod 2 in Y and floor(Y_old/2) in Z. If epsilon=0,
or epsilon=1 and V>0, the scan guard holds. Copying D into W takes exactly N
steps. The mixed quantity d(Q+D)+V rises by one per copy step: an ordinary
step increments V, and a wrap replaces V=d-1 by zero while incrementing
Q+D. Thus it changes from (d+r)N to (d+r+1)N. At D=0, `mask`
transfers every Z unit to Y
without changing W,Q,D. It produces ceil(Y_old/2). Then `restore` copies all
N units of W back into D while decreasing Q by N. This reaches precisely
the next candidate's displayed configuration. All lower guards hold on
these intended steps. The mask loop ends with Y=ceil(Y_old/2)<=M, so its B
decrements are legal. There K=B+N+V is positive; the restore loop has
K=B+W+V>=W. At a wrap, K=M+W+d-1-Y>=d-2. Also q>=N throughout, so the Q
decrements are legal. Restoration of the mask does not need N>=Y.

If epsilon=1,V=0,Z>=1, the candidate is the first applicable genuine
fraction. The `grow` loop transfers Q=q-N units into D, `clear` reduces Z to
one, and `restart` returns to a canonical start with input q=m_i N/d>N.
At r=H, Y=1,Z=0, so there is no transition, irrespective of V. This realizes
FRACTRAN halting when no genuine fraction applies. A source instruction
never occurs at r=0, which excludes a zero-growth restart cycle.

The reserve does not prevent an infinite intended simulation. Before a
genuine acceptance there are at most H candidates. Each has at most M
halving steps and at most N scan steps. Only halving and scanning spend E,
at a cost of at most four per step. Thus their total cost is at most

    4H(M+N) <= aN.

The other rows preceding growth add reserve. Start with E>=aN. For an
accepted fraction put g=q-N=r_i N/d>=N/d; then q=N+g<=(d+1)g. Growth adds
Lg>=a q. Clearing and restarting do not spend reserve, so the next
canonical configuration has E>=a q. Induction supplies every macro of a
nonhalting source run.

## Synchronization from every correct-sector configuration

Ignore reserve guards temporarily. On a run avoiding the last three rows,
A=Y+2Z never increases, and `mask` lowers it by one. Hence there are only
finitely many mask steps. Thereafter only `halve` changes Z, raising it;
since Z<=A/2, there are only finitely many halving steps as well. Eventually
only scan, wrap, restore remain, with fixed Z. If Z>=1, only the first two
are available and decrease D; if Z=0, only restore is available and decreases
W. There is no infinite tail.

Once `grow` or `clear` is entered, their common conditions exclude the other
five rows. Growth decreases Q, clearing then decreases Z, and the path
restarts or stops. Every infinite path therefore restarts infinitely often.
The restart guard has D>=1, so its target is a canonical positive-input
configuration. It follows that uniform source halting implies termination
from every correct-sector configuration. Restoring the E guards only
deletes transitions and can create no new infinite path.

The correct sector is deterministic, and T increases at every step. Each
vertex has at most eight predecessors, since each row is a translation.
If all paths terminate, each weak component has one terminal vertex; if its
clock is t, every predecessor is at depth at most t. Thus that entire
component is finite.

## Every other invariant sector has finite components

If at least one of I=M,J=M,R=d-1 fails, `grow` is impossible: its guard forces
all three equalities. The invariant values cannot change along any directed
or undirected edge. The nonnegative integer

    D+Y+Z+W+Q+U+V+B+K+E+T

is therefore constant throughout the weak component. Only finitely many
nonnegative eleven-tuples have that sum. This argument handles the possible
overlap of row guards outside the intended sector; no determinism is
asserted there.

Combining the sectors, every weak component is finite if the source program
halts on all positive inputs. A nonhalting input, started with E=aN,T=0,
gives an infinite path of distinct clocked vertices.

## Nine individual canonical transpositions

Choose distinct primes p_i for the eleven counters and put b_i=p_i^F,
where F is a positive common multiple of every p_j-1. Then the bases are
pairwise coprime, p_i divides b_i, and b_j=1 modulo p_i for j!=i. Every
nonzero integer has a unique whole-base decomposition

    x=u product_i b_i^c_i,       c_i>=0,

where u is signed and no whole b_i divides u. Proper factors of the bases
may remain in u. A branch's guard is compiled using

    c_i=t       : x=b_i^t modulo p_i b_i^t,
    c_i>=t>0    : x=0 modulo b_i^t.

Combine compatible tests on the same counter, omit vacuous bounds, and use
CRT across the distinct prime supports. This gives one canonical source
class r(d_0). Lower tests are exact; an exact test implies the decoded
exponent is t, but may exclude residual labels. When u=1, every true exact
test passes because all other bases are one modulo p_i. Thus the tests are
sound in every residual sector and complete in the residual-one sector.

For the branch translation delta, including the E and T updates, define

    lambda=product_i b_i^delta_i.

Every decrement has an explicit lower or exact guard, so the denominator
of lambda divides both r and d_0. Put r'=lambda r and d'=lambda d_0.
These are integers with 0<=r'<d'. The single canonical transposition

    tau_{(2r)(2d_0),(2r'+1)(2d')}

swaps an even source class with an odd target class. Add the parity bridge
J=tau_{0(2),1(2)}. Contracting its pairs gives exactly the selected counter
edges. For nonzero payloads every signed residual sector is a subgraph of
the counter graph, since multiplication by lambda preserves u. Finite
components remain finite after deleting edges. The residual-one sector
retains the complete infinite witness when the source does not halt
uniformly. Replacing each contracted vertex by its two bridge endpoints
preserves finiteness of components.

The lower-only scan row includes payload zero. Its homogeneous map sends
zero to zero, so the lifted edge is just {0,1}, also an edge of J. Exact
tests exclude zero. The inverse image of payload zero under any branch is
again zero, so {0,1} is a separate finite orbit.

Since M>=4, the eight translation vectors are distinct; their independent
prime supports make the eight multipliers distinct. They all have
clock-base exponent one, so no branch has slope one or equals J. Every
guard has a nonempty box of counter configurations, hence a nonempty
source progression. We obtain exactly nine distinct individual canonical
class transpositions.

For fixed k>=9, replace J by k-8 disjoint restrictions

    tau_{(2j)(2(k-8)),(2j+1)(2(k-8))},       0<=j<k-8.

Their edge sets partition the bridge and preserve the orbit graph. These
restrictions have slope one and are distinct from one another and all
eight branch transpositions. This gives Pi^0_2-hardness at every such
fixed length, with no efficiency bound on the constants.

## Membership and scope

For a finite computable list of involutions, the orbit of x is finite if
and only if some finite set containing x is closed under all the
involutions. Such a finite set is a decidable certificate. The statement
that all integer orbits are finite therefore has the Pi^0_2 form

    for every integer x there exists a finite generator-closed set
    containing x.

Together with the reduction this proves the stated completeness result.
No conclusion about three through eight generators follows from this
argument, and no optimality or publication-novelty claim is made.

## Checks and verification

The [author checker](evidence/nine_generators.py) compares complete macros
with direct FRACTRAN semantics, checks the reserve on nonhalting prefixes,
tests disjointness in the correct sector and conservation in malformed
components, and exercises the literal compiler on signed residuals and
guard boundaries. It runs from the repository root as

```sh
uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/nine_generators.py
```

The [independent whole-conclusion examination](evidence/verify/uniform_9/report.md)
returned refutation-failed for the frozen mathematical argument, retaining
the external uniform-FRACTRAN theorem as a premise. Its separately written
checker reads the frozen table and rejects four deliberate faults. The
review covers all invariant sectors, signed payloads, the exact generator
count, padding and Pi^0_2 membership. It asserts no claim tier.

Finite checks do not substitute for the universal sector and synchronization
arguments above. This page does not change the standing of the separate
three-generator problem.
