---
name: research/models_computation/ct_finite_orbits/four_generators
title: Four-transposition families with finite helper components
desc: |
  Two exact four-generator families reduce orbit finiteness to arithmetic
  iteration: two endpoint maps on finite chains, or one affine map between
  opposite corners of finite rectangles. Their universal simulation is open.
tags: []
sources: []
created: 2026-11-04T00:00:00Z
updated: 2026-12-16T17:05:30Z
---

# Four-transposition families with finite helper components

***

The target is an undecidability reduction using four individual canonical
class transpositions. The constructions below give exact arithmetic families
in which to seek that reduction. They account for every integer orbit, but
neither supplies a universal interpreter. The
[[research/models_computation/ct_finite_orbits/five_generators/_index|uniform-halting
upper bound is five]]. These are author-recorded arguments, with finite
checks of their formulas and no independent examination of this page.

Write tau_{a(d),b(e)} for the transposition swapping a+dt with b+et for every
integer t, where the two progressions are disjoint and the residues are
canonical. The parity bridge J=tau_{0(2),1(2)} identifies {2x,2x+1} with x.
Adding tau_{(2a)(2d),(2b+1)(2e)} then gives the undirected payload edges
a+dt <-> b+et. Group orbits are the connected components of these edges.
Valuations below are taken on the absolute value of a nonzero integer.

## One finite chain and two endpoint maps

Fix an odd integer q>1, possibly composite. The helper H:2t <-> qt has
finite components. For x nonzero, write uniquely x=u 2^a q^b with u odd
and q not dividing u. With N=a+b, the component is

    u 2^(N-j) q^j,       0<=j<=N.

Partial factors of composite q may remain in u. Since 2 and q are coprime,
they do not change the description. When N>=1, the unique even q-free
endpoint is n=u2^N and the unique odd q-divisible endpoint is

    R(n)=u q^N = n (q/2)^v_2(n).

Choose two canonical partial affine maps

    F_i: r_i+d_i t -> s_i+e_i t,       i=0,1,

with d_i,e_i divisible by 2q, r_i odd and divisible by q, and s_i even
and not divisible by q. Require the source progressions to be disjoint:
gcd(d_0,d_1) does not divide r_0-r_1. The image progressions may overlap.
Each F_i edge joins an odd endpoint to an even endpoint, with no attachment
to an interior chain vertex.

The following four distinct individual CTs realize precisely these edges:

    J = tau_{0(2),1(2)},
    A = tau_{0(4),1(2q)},
    B_i = tau_{(2r_i)(2d_i),(2s_i+1)(2e_i)},       i=0,1.

Their residues are canonical and opposite parity makes their supporting
classes disjoint. The even class of A is 0 modulo 4, while those of B_i
are 2 modulo 4; source disjointness distinguishes B_0 from B_1. None has
J's full even support.

Contracting each finite helper chain gives the partial function on

    X_q = {n in Z: n is even and q does not divide n}

defined by

    P(n)=s_i+e_i (R(n)-r_i)/d_i
         if R(n)=r_i modulo d_i,

and undefined when neither source condition holds. Source disjointness
gives at most one successor. Each image progression supplies at most one
predecessor: invert F_i, then replace the maximal whole power q^b by 2^b.
Thus there are at most two predecessors. Disjoint image progressions would
make P injective, but are not needed for the correspondence.

The four-CT group has all integer orbits finite exactly when every weak
component of P is finite. Undoing the contraction replaces each vertex by
one finite chain and each payload by its parity pair. The singleton
helper components have no endpoint-map attachments. Zero contributes
only {0,1}, on which J and A agree and both B_i act trivially. Signed u
accounts for negative inputs without an additional hypothesis.

For example, q=3 and

    F_0: 3+12t -> 2+6t,
    F_1: 9+12t -> 4+6t

give a permutation of X_3. Its formula is (R(n)+1)/2 when R(n)=3 modulo
4 and (R(n)-1)/2 when R(n)=1 modulo 4. It fixes 2 and 4 and has the cycle
(8,14,10). No assertion about all its orbits is made.

## Growth removes the need for reversibility

Let P be any deterministic partial map on a subset of Z, and suppose

    |P(x)| >= lambda |x|-C       whenever P(x) is defined,
    lambda>1, C>=0.

Then every weak component is finite if and only if every forward orbit
is finite, meaning it terminates or eventually repeats. To prove the
nontrivial direction, take a terminal or cycle and let B be the maximum
of the absolute values on it and C/(lambda-1). A point with |x|>B has
strictly increasing absolute values as long as its forward orbit is
defined, so cannot reach that terminal or cycle. All its predecessors
therefore lie in the finite interval [-B,B]. When every forward orbit
is finite, endpoints of an edge have the same eventual terminal or
cycle; hence this accounts for each whole weak component. Merging
trajectories cause no difficulty.

For the endpoint family, a sufficient condition is

    lambda = (q/2) min_i(e_i/d_i) > 1,
    C = max_i |s_i-e_i r_i/d_i|.

Indeed v_2(n)>=1 on X_q. Under this condition, all integer group orbits
are finite exactly when every forward P-orbit is finite. This gives a
possible interface to uniform halting without a reversible source machine.
It does not supply that machine or its encoding. A growing encoding must
also allow unbounded terminal codes: only finitely many integers can flow
to a fixed finite set of terminal values.

The [[research/models_computation/ct_finite_orbits/coupled_headers|coupled-header
construction]] specializes this endpoint family and extends the transfer
from 2 to a divisor p of q-1. Its exact instruction retains a consumed
run as q-ary digit history and writes a selected output digit. It closes
the arithmetic operation on all signed codes; implementing a universal
source scanner through the next reparse remains open.

## Two finite transfers and one opposite-corner map

Let p,q,r,s be four distinct primes. The three helpers

    J = tau_{0(2),1(2)},
    A = tau_{0(2p),1(2q)},
    B = tau_{0(2r),1(2s)}

give payload edges pt <-> qt and rt <-> st. For x nonzero write
x=u p^a q^b r^c s^f, with gcd(u,pqrs)=1, N=a+b and M=c+f. Its helper
component is precisely

    {u p^(N-i) q^i r^(M-j) s^j: 0<=i<=N, 0<=j<=M}.

Both transfers preserve u,N,M, and their independent moves connect this
whole rectangle. Its lift has 2(N+1)(M+1) vertices. The zero helper
component is {0,1}.

Choose positive d,e and canonical a,b such that

    pr divides d,       gcd(a,pr)=1,
    qs divides e,       gcd(b,qs)=1.

Add C=tau_{(2a)(2d),(2b+1)(2e)}. It is distinct from all three helpers,
whose even residues are zero. Its payload map is F(a+dt)=b+et. Each
helper component has at most one F source: it must be the p,r-free
corner u q^N s^M. It has at most one F target: the q,s-free corner
u p^N r^M.

Set X={x in Z:gcd(x,pr)=1} and Y={y in Z:gcd(y,qs)=1}. The correspondence
between opposite corners is the bijection

    R:Y -> X,
    R(y)=y (q/p)^v_p(y) (s/r)^v_r(y),

where valuations are taken on |y|. Its inverse replaces every factor q
by p and every factor s by r. The quotient graph is exactly the
injective partial map

    T(x)=R(b+e(x-a)/d),       x in a+dZ.

Every four-CT orbit is finite if and only if every weak component of T
is finite. There are no missing components: every nonzero helper
component has its representative in X, and the zero pair has no C edge.
Thus the question reduces to the absence of infinite forward and
backward trajectories of this displayed arithmetic map.

Negation changes (a,b) to (d-a,e-b), with the same other parameters.
This follows from -F(-x)=(e/d)x+ea/d-b and from R(-y)=-R(y).
Canonical residues ensure that F preserves sign. Consequently the
all-integer question is the conjunction of the two positive-input
questions with those parameter pairs; solving just one is insufficient.

If q>p, s>r and e>d, then

    |T(x)| >= (e/d)|x|-|b-ea/d|.

The growth argument above applies, so only forward finiteness needs to
be encoded in this parameter range.

## The encoding attempted and where it fails

For the endpoint family, a direct proposal stores a run length and an
independent odd word payload as n=2^a u. Write u=2^h z+r, where the
h-bit head r is nonzero. After the transfer, y=q^a u. A proposed
production deleting that head and appending a fixed base-q word A would
ask an affine branch to output

    q^(a+ell) z+A = (q^ell/2^h)y+A-q^(a+ell)r/2^h.

For each fixed a, infinitely many possible tails z force the slope
q^ell/2^h. The required offset varies with a. Two fixed affine branches
cannot supply the infinitely many offsets when a ranges freely. This
defeats the independent run/word encoding; it does not rule out a
coupled encoding or several intermediate passes.

The rectangle proposal tries to retain a length marker in one prime
exponent while the other transfer processes a word. A nonzero affine
offset can erase that marker: v_l(alpha x+beta)=v_l(beta) whenever
v_l(alpha x)>v_l(beta). For the concrete parameters
(p,q,r,s; a,d,b,e)=(2,3,5,7; 1,10,1,21), the map sends
x=81=3^4 to y=(21x-11)/10=169, and normalization leaves 169 unchanged.
The independent 3-exponent marker is lost. Furthermore, the helpers
already connect all positions of their rectangle; different interior
positions cannot serve as distinct machine configurations. Data must be
encoded in the component invariants, with a proof of what the affine
map does to them.

Arbitrarily long feasible finite itineraries do not fill this gap. Take
(p,q,r,s; a,d,b,e)=(2,3,5,7; 1,10,2,21) and require every step to return
to the source progression without either prime replacement. Such a step
is x -> (21x-1)/10. A word of k returns is possible exactly when

    11x-1 = 0 modulo 10^(k+1).

There are infinitely many signed integer solutions for each finite k.
An infinite itinerary of this same type would require 11x-1 to be
divisible by every power of 10, hence x=1/11, which is not an integer.
This says nothing about other itineraries in that example; it shows why
finite-word feasibility cannot establish an infinite integer orbit.

The next construction must give a closed encoding for one of P or T:
an effective representation of source configurations, finite return
paths implementing each instruction, and an argument that other integer
components do not create a false nonhalting answer. Proper growth has
settled the backward-branching obligation. The missing forward
simulation remains the substantive problem. Increasing guard moduli or
testing longer trajectories does not supply it.

## Executable checks

Run the owning
[[research/models_computation/ct_finite_orbits/evidence/_index|evidence entry
point]] from the repository root. `evidence/endpoint_families.py` checks
five signed endpoint families, including composite q and overlapping
image classes, and complete predecessor components in the growing case.
`evidence/corner_families.py` checks entire finite rectangular helper
components, both directions of signed connector edges, the corner
dictionary, and the finite-itinerary example. The standalone modules use
exact integer and rational arithmetic with failures active under Python
optimization. These finite checks concern the stated correspondences;
they do not establish universal computation or eventual orbit behavior.
