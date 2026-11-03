---
name: research/models_computation/ct_finite_orbits/fixed_generators
title: A fixed-generator reduction for finite group orbits
desc: |
  A candidate reduction from halting to finite orbits for 960 individual
  class transpositions: bounded simulation rounds control every configuration,
  an increasing clock makes backward cones finite, and affine residue-class
  edges encode the resulting computation graph.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T00:00:00Z
---

# A fixed-generator reduction for finite group orbits

***

## Target and conventions

The proposed conclusion is that no algorithm decides, from a list of 960
individual canonical class transpositions of Z, whether every orbit of the
group they generate is finite. There is no bound on the sizes of the finite
orbits. A class transposition of disjoint classes r(m), s(n), with canonical
residues 0 <= r < m and 0 <= s < n, interchanges r + mt and s + nt for every
integer t and fixes the other integers.

This is a research proof, not an accepted solution of
[[problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|the
three-generator problem]]. The proof below uses a published universality
theorem as an external premise. Its derivation is author-recorded, and no
verification tier is asserted.

## The fixed source machine

Use Korec's U32 from *Small universal register machines*, Theoretical Computer
Science 168 (1996), 267--301: Main Theorem (a1), printed page 268, and Figure 1,
page 269. The
[[../library/korec_1996_small_universal_register_machines/_index|source card
records the precise theorem and the diagram used for the numerical bound]].
It has eight registers R0,...,R7, 32 nonhalting instruction states, and one
Stop state. Each instruction increments one register, decrements one register
with zero left unchanged, or tests one register for zero. Its only halting
state is Stop.

Strong universality says that there is a total computable coding g such that,
on initial registers R1 = g(e), R2 = y and all other registers zero, U32
computes the unary partial recursive function with index e at y. Fix y = 0.
Consequently the set of n for which U32, started with R1 = n and all other
registers zero, halts is undecidable: an algorithm for this set would decide
whether the function with index e is defined at 0 by substituting n = g(e).
Only halting behavior and the stated instruction counts are consumed here;
the universality proof in Korec is an external input.

## A program that controls every initial configuration

For input parameter n, keep the eight work registers and add three registers:
N for the next time budget, F for remaining fuel, and C for temporary copying.
All registers range over the nonnegative integers. There are 14 additional
control states, giving 47 states including Stop:

- Ten reset states clear R0,...,R7,F,C in that order. Each repeatedly decrements
  its designated register while positive, then advances to the next state.
  The last reset state advances to LOAD. Neither N nor the clock introduced
  below is cleared.
- LOAD adds n to R1 and advances to COPY1.
- COPY1, while N is positive, simultaneously decrements N and increments F and
  C. At N = 0 it advances to COPY2.
- COPY2, while C is positive, simultaneously decrements C and increments N.
  At C = 0 it enters U32's initial state.
- ADV increments N and returns to the first reset state.

At each nonhalting U32 state, zero fuel sends control to ADV. With positive
fuel, execute one U32 instruction and decrement F in the same step. Stop has
no outgoing step, regardless of F. Thus arriving at Stop on the last fuel
unit counts as halting.

These simultaneous updates are a definition of the intermediate program,
not an invocation of a universality theorem for a different instruction set.
They will be represented by single rational multipliers. Every instruction is
an injective translation on each of finitely many zero-pattern branches.
Saturating decrement has two such branches. LOAD is addition by n, not erasure
of a register, and is injective even when entered with arbitrary data.

**Mortality equivalence.** Every configuration of this program eventually
halts if and only if U32 halts from the prescribed input n.

To prove this, first start at an arbitrary control state with arbitrary finite
register values. A reset loop terminates because it decreases its register.
COPY1 terminates because it decreases N, and COPY2 because it decreases C.
A simulation episode lasts at most its initial fuel plus the transfer to ADV,
unless Stop is reached earlier. Hence the trajectory either halts or enters
the first reset state in finite time. Entering partway through a reset can
leave dirty work registers, but this affects at most the initial incomplete
round before ADV returns to the first reset state.

After a full reset and LOAD, R1 = n, the other work registers are zero, and
F = C = 0. The two copy phases preserve N, set F = N, and return C to zero.
The ensuing episode therefore executes U32 on input n for at most N steps.
Each unsuccessful episode increases N by one. If that computation halts in T
steps, every trajectory eventually reaches Stop, since the successive budgets
reach T. This includes T = 0 because Stop halts even with no fuel. If the
computation never halts, starting at the first reset state with all registers
zero gives an infinite trajectory through budgets 0,1,2,... .

## From halting to finite connected components

Add a register H, incremented by one on every defined step, including all
reset, copy, loading and control-transfer steps. H is never tested or cleared.
Call the resulting partial deterministic transition map T_n. Adding H does
not change whether any given forward trajectory halts.

Every configuration has finite in-degree: each branch is an injective
translation, and the number of branches is finite. Every step increases H
by exactly one. If every trajectory halts, let z be the terminal configuration
of a vertex v. Adjacent vertices in the undirected transition graph have the
same terminal configuration, so every connected component consists of the
predecessors of a single z. If H(z) = h, every predecessor reaches z in at most
h steps. Finite in-degree and finite depth make this component finite.

Conversely, a nonhalting forward trajectory has distinct H-values and therefore
lies in an infinite component. We have proved

\[
U32(n)\text{ halts}
\quad\Longleftrightarrow\quad
\text{every undirected component of }T_n\text{ is finite}.
\]

The use of a clock is essential to this implication. A deterministic program
whose runs all halt can have an infinite backward tree when no bound on its
backward depth is available. Reversibility is unnecessary here.

## Encoding every graph edge by a class transposition

Assign the primes 3,5,7,11,13,17,19,23 to R0,...,R7 respectively, and primes
2,31,29,37 to F,N,C,H respectively. Every nonzero integer payload has a unique
factorization

\[
x=u\,37^H2^F31^N29^C\prod_{j=0}^{7}p_j^{R_j},
\qquad \gcd(u,2\cdot3\cdot5\cdot7\cdot11\cdot13\cdot17\cdot19
\cdot23\cdot29\cdot31\cdot37)=1.
\]

The label u can be positive or negative. Each label carries one copy of all
register configurations. A branch changing the register vector by delta
multiplies x by the positive rational number

\[
\lambda=37\prod_{j=0}^{7}p_j^{\delta_j}
2^{\delta_F}31^{\delta_N}29^{\delta_C}.
\]

Its denominator consists of primes for registers decremented by one; their
positivity guards ensure divisibility. A zero-pattern guard is a finite union
of residue classes. Partition it into canonical classes r(d) so that the
denominator of lambda divides both r and d. Then the branch maps

\[
r+dt\longmapsto r'+d't,
\qquad r'=\lambda r,\quad d'=\lambda d.
\]

Here d' and r' are integers, d' > 0, and 0 <= r' < d'. The parameter n appears
only in LOAD's multiplier 37 times 5^n. Its source domain is the entire payload
line, represented by the single class 0(1).

Number the 47 states from 0 to 46 and take M = 128. Encode two copies by

\[
L_i(x)=2i+Mx,\qquad R_i(x)=2i+1+Mx.
\]

For each source branch r(d) in state i with target state j, insert the
individual class transposition

\[
\tau_{(2i+Mr)(Md),\ (2j+1+Mr')(Md')}.
\]

Both residues are canonical, since 2i and 2j+1 are smaller than M. The two
classes are disjoint by parity. This generator gives precisely the undirected
edges L_i(x)--R_j(lambda x) for that branch. Different generators may have
overlapping targets: these represent the distinct predecessors of a machine
configuration and cause no extra edges.

Finally add B = tau_{0(2),1(2)}, joining L_i(x) to R_i(x). Contracting these
edges identifies the two copies and gives exactly the undirected transition
graph of T_n on each nonzero label. Each vertex was replaced by two vertices,
so a component before contraction is finite exactly when its contracted
component is finite. The graph whose edges are the generator transpositions
has the group orbits as its connected components.

There are two remaining classes of integer codes. Payload zero gives only the
94 points L_i(0), R_i(0), a closed finite set because multiplication by a
nonzero rational maps zero to zero and nonzero payloads to nonzero payloads.
The unused residues 94,...,127 modulo M are touched only by B, which pairs
them into two-point orbits. Negative payloads have the same nonnegative
register exponents as positive ones and were already included by signed u.
Thus no unencoded integer creates an infinite orbit.

## Counting generators

A partition adapted to each control state avoids the product of all register
primes. At every U32 instruction state, the timeout domain F = 0 consists of
the single class 1(2). For F > 0, an increment instruction
needs just 0(2). A zero test or saturating decrement of the register with
prime p needs the p classes

\[
2j\pmod{2p},\qquad 0\leq j<p.
\]

The j = 0 class has a positive work register, and the remaining classes have
a zero work register. Any decremented register prime divides the source
residue and modulus. Since p <= 23, each of the 32 nonhalting instruction
states needs at most 1 + 23 = 24 generators. Stop needs none.

A reset state for a register with prime p needs p residue classes modulo p.
The ten reset states therefore need

\[
(3+5+7+11+13+17+19+23)+2+29=129
\]

generators. COPY1 needs 31, COPY2 needs 29, and LOAD, ADV and B each need one.
The total is bounded by

\[
32\cdot24+129+31+29+1+1+1=960.
\]

The finite instruction template and these partitions are independent of n.
All integers in the output are effectively computable from n, including 5^n;
no efficiency bound is needed for an undecidability reduction.

To give exactly 960 generators, replace B by as many disjoint restrictions
as necessary. Replacing it by t transpositions

\[
\tau_{(2j)(2t),(2j+1)(2t)},\qquad 0\leq j<t,
\]

preserves its complete set of edges and increases the generator count by t-1.
Each restriction is a canonical class transposition. The transition letters
have nonunit slope, since their multipliers contain the otherwise unused
clock prime 37, and cannot coincide with these slope-one restrictions.

The effective output therefore consists of exactly 960 individual class
transpositions, and all its group orbits are finite if and only if U32(n)
halts. A decision procedure for those lists would decide an undecidable
halting set. This concludes the proposed reduction.

## Remaining questions and verification

The construction gives a fixed upper bound and leaves k = 3 open. It does not
identify the smallest k, nor assert that 960 is close to optimal. Compressing
the source computation or its residue-class partitions can lower the upper
bound; obtaining three generators needs a substantially stronger encoding.

This proof consumes Korec's universality theorem at its published standing.
The source statement, instruction types, eight registers and 32 nonhalting
states were checked against printed pages 267--269; the universality proof was
not reconstructed. The direct graph encoding supplies its own handling of
arbitrary states, multiple predecessors, signs, zero payload and unused codes.
It does not consume Kari--Ollinger's or Morita's mortality-preservation claims.

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/report|A
fresh-context adversarial review of the complete reduction]] examined the
mathematical sections from the target through the generator count on
2026-11-03, taking Korec's universality theorem as an explicit external premise.
It found no refutation and checked the source diagram, arbitrary configurations,
the graph equivalence, every exceptional integer class and padding. Its
independent executable check is retained with the report. This is focused
independent scrutiny of the whole reduction, not a graded tier assertion or a
reconstruction of the source's universality proof.
