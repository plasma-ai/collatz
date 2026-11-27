---
name: theory/g0_cycles/L2949_boundary_maximum_cycle_consumer/_proof
desc: "Exact forced-run reconstruction proves the maximum graph equivalence, and source parity proves nonempty local intervals."
tags: []
sources: []
created: 2026-10-28T19:10:21Z
updated: 2026-10-28T19:10:21Z
---

# theory/g0_cycles/L2949_boundary_maximum_cycle_consumer/_proof

All phase indices are modulo d. A cycle is presented by positive odd
integers with exact exponents in 3x+c=2^e x_next. No primitive-period
claim is needed. The source-local assertion concerns a nontrivial ordinary
cycle, so all its odd states are greater than one.

## The interval and the exact edge

For an integer boundary u at phase j, define

    y_(j,i)=3^i 2^(ell_j+1-i)u-c,  0<=i<=ell_j.

All values are odd integers. The first exceeds c exactly when
u>c/2^ell_j, which gives the stated lower bound. The values increase
strictly with i, because y+c is multiplied by 3/2. The last value is
2*3^ell_j*u-c. Since M and c are odd, this value is below M exactly
when 2*3^ell_j*u<=M+c-2, giving the upper bound. Thus the interval
is equivalent to c<y_(j,i)<M at every position in the block.

For i<ell_j, direct substitution gives

    3y_(j,i)+c=2y_(j,i+1).

The next value is odd, so these rows have exact exponent one. At the
last position put n=3^(ell_j+1)u-c. The lower bound on u gives n>0.
Writing n=2^k w with w odd gives

    3y_(j,ell_j)+c=2^(k+1)w.

To match the next block requires w=2^(ell_next+1)u_next-c,
which is precisely the edge rule. Whenever that edge exists, it supplies
an exact positive-exponent integer row to the next block. In particular
it checks the complete row, not just its divisibility by a smaller modulus.

Following a graph cycle reconstructs all the blocks and their seam. The
phase index advances on each edge, so its length is a multiple of d.
There is no upper bound on that multiple or on the sum of the exponents.
The resulting actual cycle is nontrivial for c=1 because every state is
greater than one. Its own composed affine equation supplies its full
determinant divisibility. No equation equates that determinant with one
attached to a different source.

## Converse and the finite-graph formulations

Suppose a cycle has the stated repeated block pattern and c<y<M.
Along ell_j exponent-one rows,

    y_(j,ell_j)+c=3^ell_j (y_(j,0)+c)/2^ell_j.

The left side is even, so 2^(ell_j+1) divides y_(j,0)+c.
Consequently u_j=(y_(j,0)+c)/2^(ell_j+1) is an integer.
The bounds on the block's first and last values put u_j in the exact
interval above. The next exact exponent is k+1 by the final-row identity,
and its next boundary satisfies the graph edge rule. The closed target
therefore supplies a closed directed walk. If a vertex repeats before the
end, remove the intervening repetitions to obtain a directed graph cycle.
Conversely each graph cycle already supplies a target, so this proves
the claimed existence equivalence, without asserting a bijection between
primitive orbit classes and decorated boundary cycles.

Iteratively deleting vertices of indegree zero from a finite graph of
outdegree at most one leaves exactly its cycle vertices. Hence the
remaining kernel is nonempty exactly when a directed cycle exists.
A cycle gives a nonzero nonnegative integer circulation by putting unit
mass on its edges. Conversely, from an edge with positive mass in a
nonzero nonnegative circulation, flow conservation supplies a positive
outgoing edge at every reached vertex. A repeated vertex then yields a
directed cycle. These implications do not infer a circulation from local
vertex existence.

## Nonempty local intervals for an ordinary binary source

Let a source block consist of ell_j exponent-two rows and its free edge,
whose exponent is 1+delta_j, with delta_j in {0,1}. There is at most
one delta_j=1. Let x_start and x_end be the first and last source
states of this block. An exponent-two row gives

    x_next-1=3(x-1)/4.

Oddness of x_end implies that

    v_j=(x_start-1)/2^(2ell_j+1)

is a positive integer, and then x_end=1+2*3^ell_j*v_j. The free
source row gives the complete boundary relation

    3^(ell_j+1)v_j+1-delta_j
      =2^(2ell_next+1+delta_j)v_next.              (S)

For delta_j=0, oddness of the next source state gives v_j odd.
For delta_j=1, that next state is
1+3^(ell_j+1)v_j/2, so v_j is divisible by four.

When the preceding free edge has delta=0, relation (S) modulo three
gives v_j=2 modulo three. In the pattern with no retained two this
holds everywhere, so all v_j are positive odd integers at least five.
With one retained two, its own v is at least four. The next free edge
is a source one, and (S) at the retained edge gives that its v is a
positive odd multiple of three, hence at least three. Every other v is
again at least five. A nontrivial binary source has at least one source
one; otherwise every row would strictly decrease a state greater than one.
Thus the retained edge and the following edge are distinct, as used here.

Because x_end<=M, the upper graph bound U_j is at least v_j. For c=1
the lower bound L_j is either one or two. The inequalities v_j>=3
therefore give L_j<=v_j<=U_j at every phase. This proves only local
nonemptiness. The source v_j need not follow the target edge rule, and
no closed target or nonzero circulation has been deduced.

## Scope and controls

The graph equivalence is valid for any positive odd forcing c and does
not exclude its cycles. Native changed-forcing examples can have an
empty cyclic kernel even when all vertex intervals are nonempty; the
exact examples and evidence are in the
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/maximum_returns|maximum-return experiment]].
The interval lemma uses every row of one positive ordinary integer
binary source, not a rational word or an unclosed local path. A uniform
ordinary supplier and treatment of nonbinary sources remain open.
