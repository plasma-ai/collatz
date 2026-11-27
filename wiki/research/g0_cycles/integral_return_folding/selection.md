---
name: research/g0_cycles/integral_return_folding/selection
desc: "Exact phase-changing return folds, complete finite compatibility tests, and the missing ordinary-source selector."
tags: []
sources: []
created: 2026-10-27T12:31:02Z
updated: 2026-10-27T12:31:02Z
---

# research/g0_cycles/integral_return_folding/selection

The ordinary-source selection problem remains open. A complete restricted
operation is L2440, retained under
[[theory/g0_cycles/L2440_two_state_return_fold/_index|L2440, whose proof
and evidence retain all six rows]]. It uses no analytic or continued-fraction premise.

## Two-state operation

Put

    U=(1,2,1,2,2), V=(1,2,1,2,1,2,2),
    I=(2,1,1,2,2,1,2,1,2,2),
    J=(1,1,2,2,2,1,2,1,2,2),
    Z=(1,2,1,2,2,2,1,1,2,2).

At states H0=(79x-115)/54 and H1=(79x-85)/96, U,V are self-loops.
Their targets are respectively (1,3,1,1,2), (1,3,1,2,1,1,2) at H0 and
(1,1,2,1,3), (1,2,1,1,2,1,3) at H1. Each background loop saves one exit.
J changes H0 to H1 with target (2,2,1,2,1,2,1,1,1,1,3,3), saving zero;
Z changes H1 to H0 with target (1,1,3,1,1,1,3,1), saving four.

The targets have lengths 12 and 8 at J and Z, with exponent totals 20
and 12. The sources both have length 10, total 16. Thus each closed
walk has exactly the same overall K,A on source and target. For n_U,n_V
background atoms and r defect pairs, exits decrease by n_U+n_V+4r.
Both backgrounds may be inserted in arbitrary numbers and order at
either state. The complete grammar is finite; its word lengths are not
bounded. Every source and target letter and boundary equation is retained.

The exact bridge conditions for H_s=(u_s,v_s), H_t=(u_t,v_t) are

    u_t/u_s=3^(k'-k)2^(a-a'),
    N(target)=2^a' v_t+3^(k'-k)u_s N(source)-3^k' v_s.

On a closed ordinary source the constructed target lies both in
Z[1/6] and in the rational cycle lattice with conductor prime to six.
It is therefore ordinary. Positive target words and positive conductor
give positivity and exact valuations. A<2K makes the target nontrivial.
For a primitive source turn the smaller target exit count contradicts
least-block choice. A repeated source presentation alone does not give
that primitive comparison. This is descent, not an unconditional
exclusion of every source cycle in the grammar.

The source grammar omits three consecutive ones and many other words.
Its sign twin negates the translations and retains the minus controls;
the minus cycle through 5 has no 22, and the controls through 17 and
the two multiplier-five controls have nonbinary letters. All original
H19, alias and finite ordinary-continuation controls remain untouched.

## Complete fixed-map and bridge comparisons

The exact data of U,V are (N,D)=(319,13),(3767,-139), with determinant
-93312. The 35 and 210 positive target compositions give all 7350
possible fixed maps closing on the two atoms. This covers arbitrary
rational coefficients, because two target choices determine u,v.
Requiring targets for J and Z leaves only

    x, (32x-23)/27, (4x-1)/3, (3x+1)/2, (16x-7)/9,

all exit-preserving shifts. This complete comparison is durable in
L2440's evidence. It shows exactly what the phase-changing construction
repairs; it does not classify every global fold of a whole word.

Adding I as well removes the forward shift. The complete counts after
I,J,Z are 7350 -> 30 -> 14 -> 4. On the induced basis U,UV, there are
35*31824=1,113,840 positive target pairs, determinant -23887872. The
same I,J,Z tests leave the same four shifts, with counts 30,14,4.
All comparisons require unchanged k,a on each separate atom.

For phase bridges, group states by slope modulo 2^Z3^Z. Given any two
states in a class, the slope ratio determines k',a' uniquely; reject
k'<0 or a'<k'. Compute the required numerator by the bridge formula,
then decode its exact rational word for that k',a'. This gives a
complete finite graph on the specified pool, not an emission cap.

The U,V pool has 7072 distinct slopes, 3903 classes and 21386 ordered
within-class pairs. The I,J,Z bridge counts are 262,288,282; their
nonloop counts are 232,253,238. If k',a' must equal the source k,a,
the counts are 30,35,44 and every edge is a self-loop.

For a defect sequence, multiply the weighted edge relations, with
edge weight equal to source exits minus target exits plus the savings
of one U and V loop at the departing state. The best diagonal entry
for (I,Z) is zero. For (J,Z) it is eight, achieved by the two L2440
states. No fixed self-loop state gives positive saving for (J,Z).

This I,Z failure is not caused only by a sparse induced target search.
The full U,UV pool has 1,113,840 states and 3,058,156 within-class
ordered pairs. I,J,Z have 437,498,2434 bridge edges, of which
407,463,2345 are nonloops. Weighted products, now including one U and
UV loop before every defect, have best diagonal zero for (I,Z),
(I,J,Z), (I,I,Z), and (I,Z,Z). They have value ten for (J,Z).
These are complete finite graph decisions for those pools and alignments,
not barriers to all basis depths or alternative source decompositions.

Grouping I(UV)^n Z as a single atom for n=0,1,2,3,4 gives no strictly
descending fixed map among the original 7350. This is five finite tests,
with no inference about all padding lengths.

## Residue-conditioned contraction test

A source-conditioned division can use a denominator sharing a factor
with the conductor, provided actual ordinary residues cancel it. A
tested family is

    H_b(x)=((q-1)x+b)/q,
    b odd, b=-(q-1)x mod q, |b|<=s*q,
    q in {5,7,13,17,19,31}, s in {2,8}.

For a source atom with k,a,N and boundary residue r, transport

    r'=(3^k r+N)2^(-a) mod q,
    N(target)=((q-1)N+2^a b'-3^k b)/q.

Enumerate all positive target words with that same k,a. Keep an edge
only when all its target prefix values are strictly below the source
block's maximum for every x>=65537. This is a finite exact affine
comparison: find a source prefix line with largest slope that dominates
at 65537, then compare each target prefix's slope and endpoint value.

For the five labels U,V,I,J,Z, every one of the twelve specified finite
boxes has empty universal viability kernel. Here viability means that
every surviving state has at least one outgoing edge of every label
ending in the kernel. All states disappear in the first pruning round.
This rejects that uniform local certificate. It does not reject a
state selected using the full source word, further source guards,
variable target phases, or larger boxes.

The conditional maximum consumer is valid. A finite residue-state graph
with justified complete source coverage and strict prefix domination
can follow a periodic ordinary source forever. Repetition of a state
and source phase gives a closed positive ordinary target with smaller
maximum. Its period may be a multiple of the source period: this does
not harm maximum descent. A complete target word with the same overall
slope excludes the trivial cycle. The missing input is the graph and
its coverage, not the finite-state extraction argument.

## Open selection link

Target phase changes genuinely repair a fixed-map obstruction, but neither
complete tested core pool handles I,Z. An expanded source-conditioned
phase graph should therefore start with I,Z, retaining actual ordinary
residues and the simultaneous inverse guards rather than demanding every
background label at every intermediate state. The full clock-to-state
coupling remains unproved. No alternative successor, missing carry,
independent residue model or extrapolation of a finite padding test is
permitted as the missing input.

The [[research/g0_cycles/integral_return_folding/evidence/_index|local evidence]]
reconstructs both complete pools, their weighted phase graphs, the five
grouped-padding tests and all twelve residue boxes. These finite decisions
are author-recorded; they do not establish a full-source obstruction.
