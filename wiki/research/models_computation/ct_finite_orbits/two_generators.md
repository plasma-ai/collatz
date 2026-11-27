---
name: research/models_computation/ct_finite_orbits/two_generators
title: Deciding finite orbits for two class transpositions
desc: |
  A complete arithmetic decision procedure for two individual class
  transpositions. At most two internal routing patterns reduce the orbit
  question to one partial affine map or four restricted four-step maps.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-25T05:30:46Z
---

# Deciding finite orbits for two class transpositions

***

Every-orbit finiteness is decidable for two given individual canonical class
transpositions of the integers. The argument below is an author-recorded
proof; no publication novelty or verification tier is asserted. It concerns
the two-generator variant of
[[problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|Kourovka
18.47(a)]], not its three-generator target.

## Target and notation

An individual canonical class transposition swaps r+mk with s+nk for all
integers k, where 0<=r<m, 0<=s<n, and the two residue classes are disjoint.
Let a swap A0=r0+m0 Z with A1=r1+m1 Z, and let b swap B0=s0+n0 Z with
B1=s1+n1 Z. The input comprises these eight integers. The target is to decide
whether every orbit of <a,b> on Z is finite. Orbit sizes need not be bounded.

Every generator preserves the nonnegative integers and the negative integers
separately, because r+mk is nonnegative exactly when k>=0. Its nontrivial
edges form a matching. The graph with all a and b edges has maximum degree
two, and its connected components are the group orbits. Duplicate a/b edges
may be retained as parallel edges or suppressed; neither convention changes
components.

## Lemma 1: a single canonical partial affine map

Consider F:r+d Z -> s+e Z, F(r+dt)=s+et, where d,e>0 and r,s are canonical.
The undirected graph of F has an infinite component if and only if one of
its domain and image arithmetic progressions is a proper subset of the other.
Thus the question is decided by divisibility and congruence.

Proof. Write e/d=p/q in lowest terms. If p,q>1, put

    Y(x)=(d-e)x-(ds-er).

For every F edge, Y(F(x))=(p/q)Y(x). An infinite forward trajectory would
imply q^j divides the fixed integer Y(x) for every j, so Y(x)=0 and the
trajectory is a fixed point. Similarly, an infinite backward trajectory
would imply Y(x)=0 using p>1. Every infinite component of an injective partial
map has an infinite forward or backward trajectory, so none exists here.

If q=1 and p>1, then e=pd. The image is either disjoint from the domain,
or a proper subset of it. In the first case all components have at most two
vertices. In the second, the domain is forward invariant; F is an affine
expansion and every point except its possible fixed point has infinite
forward trajectory. For example, x=r+d works: F(x)=s+e>x. If p=1 and q>1,
apply the same reasoning to F inverse. If p=q=1, the two progressions are
equal or disjoint. When equal, canonical residues imply r=s and F is the
identity. This proves the criterion.

## Lemma 2: at most two endpoint-routing patterns

Say a b edge has pattern ij if its B0 endpoint lies in Ai and its B1 endpoint
lies in Aj. Let S_a be the subset of {00,01,10,11} of occurring patterns.
Define S_b similarly with the roles of a and b interchanged. Then |S_a|<=2
and |S_b|<=2.

Proof. Set g=gcd(m0,m1), and let delta=r1-r0 modulo g. Disjointness of A0
and A1 says delta is nonzero. As the b-edge index ell varies, the pair of
endpoints modulo g lies in a coset of the cyclic subgroup

    H=<(n0,n1)> <= (Z/g Z)^2.

An occurring pattern ij supplies the corner (r_i,r_j) of the rectangle with
coordinates r0,r1. If three corners occurred, subtracting the two pairs that
share respectively the first and the second coordinate would show

    (delta,0) in H,    (0,delta) in H.

If delta has order h>1, these elements generate C_h x C_h, a noncyclic group.
That is impossible inside the cyclic group H. Hence at most two corners,
and therefore at most two actual routing patterns, occur. Swap a and b for
the other assertion.

The routing bound also appears, in residue form, as
[[../library/iskra_2026_finite_orders_products_two_class_transpositions_divide_840/lemma_6_1|Lemma
6.1 of Iskra's preprint *Finite Orders of Products of Two Class Transpositions
Divide 840* (arXiv:2610.01793v1, unrefereed)]]: if the endpoint pairs of b's
edges take three of the four values (r_i,r_j) modulo gcd(m0,m1), then
gcd(m0,m1) divides r1-r0, which the disjointness of A0 and A1 excludes. The
proof above is self-contained; the algorithm does not use the paper's
finite-order bound or its proof.

## Computing a routing pattern

Pattern ij occurs exactly when the two linear congruences

    n0 ell = r_i-s0 (mod m_i),
    n1 ell = r_j-s1 (mod m_j)

have a simultaneous solution. Their solvability and their full solution are
effective gcd and generalized-CRT computations. When solvable, write
ell=ell0+L z with L>0 and 0<=ell0<L. On contracted a-edge indices the b edges
of that pattern give the partial affine bijection

    R_ij : r+d Z -> s+e Z,
    r=(s0+n0 ell0-r_i)/m_i,  d=n0 L/m_i,
    s=(s1+n1 ell0-r_j)/m_j,  e=n1 L/m_j.

All these numbers are integers and d,e>0. Moreover 0<=r<d and 0<=s<e.
For example, the numerator of r is an integer multiple of m_i, is greater
than -m_i, and is less than n0 L. These inequalities give the assertion.

## Case 1: some routing set is adjacent

A subset of the four corners with at most two members is called adjacent if
it is contained in a row or a column. This includes sets of size zero or one.
Suppose S_a is adjacent. Swapping the names of A0,A1 toggles both indices of
each pattern; swapping B0,B1 transposes the patterns. We can therefore label
them so S_a is contained in {00,01}. If instead S_b is adjacent, first swap
a and b. These relabelings do not change the generated group.

Contract every a edge, identifying its two endpoints with their common
index t. A b edge joining two a edges has pattern00 or01. The pattern01
edges, oriented from the A0 slot to the A1 slot, are exactly the graph of the
single partial bijection F=R_01, if that pattern occurs. The pattern00 edges
form an additional matching E.

Every endpoint of E has no outgoing F edge. Indeed its A0 point has its
unique b edge already assigned to E, while an outgoing F edge would need
that same A0 point. Thus E joins only sinks of F. A finite component of an
injective partial map is a directed cycle, with no sink, or a finite directed
path, with exactly one sink. It follows that E can merge at most two finite
F components. There is no possible chain through three finite F components,
since an intermediate component would require two distinct sinks.

A loop of F means an a edge is also a b edge; it is a one-vertex cycle with
no sink and no E attachment. An E loop cannot occur, since distinct points
in A0 have distinct indices. Thus loops and duplicate original edges cause
no exception.

A b edge with just one endpoint in the support of a adds a leaf to a
contracted vertex; there are at most two such leaves per contracted vertex.
A b edge with neither endpoint in that support is a separate two-point
component. Undoing contraction replaces every vertex with two vertices.
These operations preserve whether every component is finite. Consequently,

    every <a,b> orbit is finite iff every F component is finite.

If pattern01 is absent, all components are finite. Otherwise Lemma 1 decides
the result from R_01.

Notice that this case does not require a missing cross-intersection Ai meet
Bj. Only the internal b-edge routing patterns matter. In particular it
covers many pairs for which all four cross-intersections are nonempty.

## Case 2: both routing sets are opposite

If neither routing set is adjacent, Lemma 2 says each is exactly one of

    D={00,11},    X={01,10}.

Define epsilon_a=0 if S_b=D and epsilon_a=1 if S_b=X. Define epsilon_b in
the same way from S_a. On any a edge whose endpoints both lie in the support
of b, the B slot is preserved if epsilon_a=0 and flipped if epsilon_a=1.
On any internal b edge the A slot is similarly controlled by epsilon_b.

Every point in the common support belongs to exactly one cell

    C_ij=Ai intersect Bj,    i,j in {0,1}.

Whenever a step stays in the common support, a and b change the cell labels
as follows:

    a: (i,j) -> (1-i, j xor epsilon_a),
    b: (i,j) -> (i xor epsilon_b, 1-j).

Let g mean apply a and then b. It changes the labels by the fixed bit flip

    (i,j) -> (i xor (1 xor epsilon_b),
              j xor (1 xor epsilon_a)).

Therefore four successive steps a,b,a,b return to the original cell,
provided all four steps remain in the common support.

For each of the four cells define H_ij to be g^2 restricted to the starting
points in C_ij whose four successive steps all stay in the common support.
At each step the slot labels fix which affine formula of the generator is
used. Thus H_ij is the restriction of one positive rational affine map to
an intersection of finitely many affine preimages of residue classes. Its
domain is either empty or one arithmetic progression, computable by linear
congruences. Its image is also one arithmetic progression. Hence H_ij is
one canonical partial affine bijection.

Here is a direct justification of the last adjective, independent of any
particular implementation. Write a nonempty domain as r+d Z with 0<=r<d.
If the image step is e>0, let s=H_ij(r). Since g^2 preserves the nonnegative
and negative integers separately, s>=0 while H_ij(r-d)=s-e<0. Therefore
0<=s<e. The image is s+e Z with canonical residue s.

The group has an infinite orbit if and only if at least one of these four
partial maps has an infinite component. One direction follows because an H
edge is a word in a,b. For the other, an infinite group component is an
infinite path or ray, since the graph has degree at most two. It contains an
infinite ray all of whose vertices are in the common support: discard an
initial endpoint if necessary. Along that ray the edge colors alternate.
Choose the starting vertex so the first outward edge is an a edge. Then
following a,b,a,b repeatedly follows the ray forever without repetition.
Its cell label returns after each block, so this is an infinite forward
trajectory of one fixed H_ij. This proves the equivalence. Infinite backward
trajectories of H also certify infinite group orbits, as its inverse is the
reverse four-letter word.

Apply Lemma 1 separately to the at most four H maps. Their proper-containment
tests decide the case.

## Explicit termination and construction of the four-step maps

The complete algorithm computes at most four patterns in each routing set.
It then takes either one partial-map test (Case 1) or four partial-map tests
(Case 2). Every suboperation is rational arithmetic, a gcd, or a linear CRT
calculation. No unbounded orbit simulation occurs in the decision procedure.

A convenient implementation represents a current restricted map as

    r+d t -> s+e t

with canonical parameters. Restricting its image to another residue class
means intersecting s+e Z with that class. If this intersection is z+L Z,
set t0=(z-s)/e and K=L/e. The refined map is

    (r+d t0)+dK u -> z+L u.

Apply the known affine generator branch to its image and then intersect the
image with the next prescribed cell. Beginning with the identity on C_ij
and repeating this operation for a,b,a,b computes H_ij. All progression
parameters remain canonical.

## Examples and executable checks

For a = tau_{0(4),1(6)} and b = tau_{0(5),1(5)}, both routing sets are X.
The four restricted maps have domain and image pairs

    0+80Z -> 0+180Z,
    76+80Z -> 176+180Z,
    265+270Z -> 115+120Z,
    1+270Z -> 1+120Z.

Neither progression properly contains the other in any pair, so every group
orbit is finite. These are the fully crossing classes in
[[../library/kohl_2011_cycle_structure_products_two_class_transpositions/_index|Kohl's
unbounded finite-cycle example]]. Finite orbits need not have bounded sizes.

For a = tau_{0(2),1(4)} and b = tau_{0(3),1(3)}, the cell 00 map includes

    0+6Z -> 0+24Z.

Here the image is a proper subset of the domain. Starting at 6 and repeatedly
applying a,b,a,b gives an infinite orbit.

[[research/models_computation/ct_finite_orbits/evidence/_index|The executable
evidence]] implements this finite decision procedure using exact integer
arithmetic. A complete census of the 2415 unordered pairs with moduli at most
six gives 2132 all-finite pairs and 283 pairs with an infinite orbit, agreeing
with Kohl's table; the evidence checks the census against the table's count of
pairs with an infinite orbit in each intersection type. Case 1
handles 2391 pairs and Case 2 handles 24. The full-crossing intersection type
contributes 573 all-finite and 68 infinite pairs. Every negative answer supplies
an integer and a word of length two or four whose iterates are infinite by the
proper-containment criterion.

The accompanying bounded trajectory checks test implementation consistency;
they do not establish the universal theorem. The proof uses only elementary
arithmetic and graph arguments, with no finite-order or universality theorem
as an external premise.

## Independent scrutiny

[[research/models_computation/ct_finite_orbits/evidence/verify/two_generators/report|A
fresh-context adversarial review]] examined the complete mathematical body from
“Target and notation” through “Examples and executable checks,” together with
the exact implementation, on 2026-11-03. It found no substantive defect in the
whole decision argument. Its separately written checker is retained with the
report and covers all 15225 pairs with moduli at most eight, 2000 larger sampled
pairs, every opposite-routing configuration, signed inputs and explicit
infinite-orbit witnesses. It also proves directly that the displayed all-finite
example has unbounded orbit sizes.

The review treats the argument as self-contained and does not independently
verify the historical source attributions. It is independent scrutiny of the
whole mathematical conclusion, not a graded verification tier or a formal proof.
The implementation differs from the one examined only in raising its failures as
explicit exceptions rather than bare assertions, and in an added check that the
census matches Kohl's count of pairs with an infinite orbit in each intersection
type; the examined "Examples and executable checks" section gained the clause
describing that check, and the statement and proof are unchanged. The decision
theorem is the claim card
[[theory/models_computation/L13481_two_transposition_finite_orbit_decision/_index|L13481]].
