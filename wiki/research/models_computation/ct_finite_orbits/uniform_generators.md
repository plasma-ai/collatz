---
name: research/models_computation/ct_finite_orbits/uniform_generators
title: Ten class transpositions from uniform halting
desc: |
  A uniform-halting reduction uses nine interpreter branches and one parity
  bridge. A nonnegative clock bounds all predecessors of a terminal vertex,
  giving Pi^0_2-completeness for every fixed generator count at least ten.
tags: []
sources: []
created: 2026-11-04T00:00:00Z
updated: 2026-11-04T00:00:00Z
---

# Ten class transpositions from uniform halting

***

## Statement and source problem

For each fixed k>=10, deciding whether k given distinct individual canonical
class transpositions have only finite group orbits on Z is Pi^0_2-complete
under computable many-one reductions. Finite orbit sizes need not have a
common bound. Each transposition swaps a+mt and b+nt for every integer t,
where m,n>0, 0<=a<m, 0<=b<n, and the two residue classes are disjoint.

The external premise is the uniform positive-input FRACTRAN theorem of
Endrullis, Grabmayer and Hendriks, *Complexity of Fractran and Productivity*,
arXiv:0903.4366v3, Theorem 2.2: given a finite ordered list of positive
fractions, deciding whether its first-applicable-fraction computation halts
on every positive integer is Pi^0_2-complete. The
[[../library/endrullis_grabmayer_hendriks_2009_fractran_productivity/_index|source
card]] records the precise version and reading scope. No fixed bound on the
source list length is assumed.

The construction uses the seven work counters and unchanged nine-branch
table in [[research/models_computation/ct_finite_orbits/fixed_generators|the
FRACTRAN interpreter]], sections "Registers, states, and interpretation",
"The nine branches" and "One complete interpreter step". The proof below
establishes the stronger property needed here: termination from every
work-counter configuration, including ones outside the intended simulation.
It then uses just a clock and a parity bridge.

## Preprocessing preserves uniform halting

Let the source list be f_1,...,f_s. Choose a prime P absent from all reduced
numerators and denominators and large enough that

    1/P < P f_1 < P^2 f_2 < ... < P^s f_s.

For an empty list the inequalities after 1/P are vacuous. Insert the clearing
fraction 1/P before the displayed scaled fractions. From every positive
input, its initial P factors are removed in finitely many clearing steps.
At a P-free visit, the first applicable original fraction f_i is selected,
then exactly i clearing steps remove the introduced P^i. Removing P factors
from an original input does not change its original fraction sequence,
because P occurs in none of the original fractions. Thus this transformation
preserves uniform halting in both directions, including arbitrary initial
P factors.

Choose a fresh prime R>P absent from all the resulting fractions and multiply
every fraction by R. Its accumulated factors do not affect any applicability
test. For any initial integer, the sequence of selected fractions is the
same as before the multiplication: at step j the new value is R^j times
the old value. All fraction values now exceed one and remain strictly
increasing in list order. Uniform halting is still equivalent.

Write the result as m_1/d<...<m_t/d with a common positive denominator d.
All m_i>d. Choose a multiple m_H of d above all m_i and form

    M = sum_i 2^(m_i-d) + 2^(m_H-d).

The final bit represents an always-applicable halting sentinel. In particular
M>=2. These are exactly the constants consumed by the nine-branch table.
The sentinel is interpreted as halting, not as an additional FRACTRAN step.

Uniform halting on all positive inputs is equivalent to halting on all
inputs N>=M. One direction is immediate. For the other, multiplication by
any positive C coprime to d preserves every applicability test and scales
every iterate by C. Taking C=d(M+1)+1 moves any nonhalting input above M.
The construction is effective; no efficiency bound on its constants is
asserted.

## Every infinite counter run reaches a valid simulation

Use work counters D,Y,Z,W,Q,U,V, all nonnegative. Branch numbers refer to
the unchanged nine-branch table. A restart means branch 9. First, any
entry to branch 7 or 8 reaches a restart or a dead end in finite time.
Their common conditions W=0,Y=1,V=0 exclude branches 1--6. Branch 7
decreases Q to zero, branch 8 then decreases Z to one, and only the
restart can remain applicable. Its additional U,D tests may instead
cause a dead end.

Suppose an infinite run has no restart. It cannot enter branch 7 or 8.
Among the remaining six branches the nonnegative quantity

    A=Y+2Z

never increases. Branches 2 and 5 decrease A by one; the other four
preserve it. Therefore branches 2 and 5 occur only finitely often. On
the remaining tail, only branch 1 changes Z, increasing it by one.
Since 2Z<=A and A is constant on this tail, branch 1 also occurs only
finitely often. Eventually only branches 3,4,6 remain, with fixed Z.
For Z>=1, branch 6 is disabled and branches 3,4 decrease D. For Z=0,
branches 3,4 are disabled and branch 6 decreases W. Neither case permits
an infinite tail. The contradiction applies after any alleged last
restart as well.

Consequently every initial work configuration halts or reaches its first
restart in finite time, and every infinite run restarts infinitely often.
This argument does not assume U+V=d-1 or any intended phase invariant.

Immediately before a restart, the guard gives

    W=0, Y=1, V=0, Q=0, Z=1, U=d-1, D>=M-1.

With N=D+1, its target is exactly

    D=N-M, Y=M, Z=W=Q=V=0, U=d-1,       N>=M.

This is the valid initial bit-test configuration at candidate numerator d.
The interpreter's macro proof remains valid at the boundary N=M: on a
skipped candidate, paired restoration needs

    floor(Y_old/2) <= floor(M/2) < M <= N

steps, so the copied N units suffice. The other nonnegativity arguments
use N>=Y and q>=N, which also hold. At a genuine acceptance q>N>=M,
so the next restart is legal. Each internal loop is finite, and the
sentinel remains the terminal configuration Y=1,Z=W=V=0.

Thus every valid initial configuration N>=M simulates its increasing
FRACTRAN run exactly. Together with the synchronization argument, this
proves

    every work-counter configuration halts
      iff the preprocessed FRACTRAN program halts on every N>=M
      iff the original FRACTRAN program halts on every positive input.

## One clock controls every predecessor component

Add a nonnegative counter T, increased by one on every branch. There is
no fuel counter, layer counter, turnaround or input connector. The
clocked program is deterministic, and each branch is a translation on
its domain, so every vertex has at most nine predecessors.

If every work configuration halts, every clocked configuration has a
terminal successor. The endpoints of an undirected edge have the same
terminal successor. Hence a whole connected component is the predecessor
set of a single terminal vertex. If that terminal has clock t, each
backward path has length at most t, because T is nonnegative and drops
by one per backward step. Its component therefore has at most

    1+9+...+9^t

vertices. All components are finite. Conversely, any infinite work run
gives infinitely many distinct clocked vertices and an infinite component.
This proves the required equivalence on the entire nonnegative lattice.

## Eight arithmetic bases and ten individual transpositions

For the eight counters D,Y,Z,W,Q,U,V,T take distinct primes p_i and
pairwise coprime bases b_i such that p_i divides b_i and b_j=1 modulo
p_i for j!=i. For example, take b_i=p_i^E where E is a common multiple
of all p_j-1. For nonzero integer x, strip maximal whole base powers:

    x=u product_i b_i^c_i,       c_i>=0,

where u is signed and no whole b_i divides u. Proper factors of the
composite bases may remain in u.

Compile each branch guard by the congruences

    c_i=t       : x=b_i^t modulo p_i b_i^t,
    c_i>=t>0    : x=0 modulo b_i^t.

Omit vacuous lower bounds and ones implied by an exact condition. CRT
combines the conditions into one canonical class r(d_0). A lower test
is exact. An exact test implies the decoded exponent really is t; it
may omit some residual labels, but admits no wrong exponent. In the
u=1 sector, the cross congruences make every true exact test pass.

For the branch update delta, including delta_T=1, put

    lambda=product_i b_i^delta_i.

Every decrement is justified by its guard, so the denominator of lambda
divides r and d_0. Thus r'=lambda r and d'=lambda d_0 are integers and
0<=r'<d'. Include the single canonical class transposition

    tau_{(2r)(2d_0),(2r'+1)(2d')},

and include J=tau_{0(2),1(2)}. The nine branch transpositions plus J give
ten generators. Contracting J's pairs gives exactly the selected
clocked counter edges. Each signed residual sector is a subgraph of the
clocked graph, and the residual-one sector retains every edge. Consequently
all integer orbits are finite in the uniform-halting case, while a
nonhalting input supplies an infinite orbit in the residual-one sector.

Every branch has an exact test on at least one work counter, excluding
payload zero. Thus {0,1} is a separate finite orbit under J. This also
accounts for zero, rather than relying only on the signed factorization.

The nine source progressions are nonempty and pairwise disjoint, by the
disjoint guards and their sound arithmetic tests. Their even supporting
classes therefore distinguish their nine transpositions. Each multiplier
has a factor b_T to exponent one and no other base has that prime support,
so none has slope one or equals J. There are exactly ten distinct
individual canonical generators.

For a fixed k>=10, replace J by k-9 disjoint restrictions

    tau_{(2j)(2(k-9)),(2j+1)(2(k-9))},       0<=j<k-9.

Their edge sets partition J's edges and preserve the orbit graph. These
slope-one generators are distinct from one another and all nine branch
generators. This proves Pi^0_2-hardness for every such fixed k.

## Membership and scope

For any finite computable list of permutations, a point has a finite
orbit precisely when it lies in a finite set closed under the generators
and their inverses. Here the generators are involutions. A proposed
finite set is a decidable certificate. Thus the all-orbits-finite property
has the form

    for every integer x there exists a finite generator-closed set S
    containing x.

This is a Pi^0_2 definition, uniformly in the input transpositions.
Combining it with the reduction proves the completeness statement.

The [[research/models_computation/ct_finite_orbits/two_generators|two-generator
procedure]] supplies the lower cases. The least undecidable fixed input
length is therefore between three and ten. This argument gives no answer
for three through nine and makes no optimality or publication-novelty claim.

## Checks and verification

The [author checker](evidence/uniform_generators.py) compares arbitrary-state
prefixes and boundary macro steps with separate sequential semantics, checks
the sparse compiler on signed integers and partial-base residuals, and compares
eight complete predecessor components with their literal ten-generator orbits.
It runs with ordinary or optimized Python and is included in the shared
[evidence entry point](evidence/main.py). These are finite defect searches;
the global conclusions rest on the mathematical arguments above.

The external premise is the uniform FRACTRAN theorem. An
[[research/models_computation/ct_finite_orbits/evidence/verify/uniform_10/report|independent
adversarial examination]] on 2026-11-04 returned **refutation-failed** for
the complete k>=10 conclusion under that premise. It examined the nine-branch
core, including the boundary N=M, as part of its subject. The retained
checker passes with ordinary and optimized Python; six deliberate faults
are rejected in both modes. No claim tier or publication novelty is asserted.

That examination does not certify the separate lower endpoint three. The
lower endpoint uses the two-generator decision procedure and its own
[[research/models_computation/ct_finite_orbits/evidence/verify/two_generators/report|independent
examination]].
