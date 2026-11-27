---
name: research/g0_cycles/shared_integer_values/dyadic_order
desc: >-
  Dyadic normalization gives an exact binary-prefix criterion for order
  reversals. Cycles of spread below eight induce a rank rotation, but the
  normalization retains a state-dependent lowbit forcing term.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T11:14:24Z
---

# research/g0_cycles/shared_integer_values/dyadic_order

The [[research/g0_cycles/shared_integer_values/_index|ordered integer-set
argument]] can retain the actual matching while changing the order used
to inspect it. The following deductions are author-recorded. They supply
a necessary normal form, not an exclusion theorem.

## Exact inversion criterion

Let Y be the distinct positive odd integers of one primitive 3x+1 cycle,
and let a=min(Y). Write

\[
 y=2^{h_y}z_y,\qquad a\le z_y<2a,\qquad h_y\ge0.
\]

The z_y are distinct: two odd integers cannot differ by a nontrivial
power of two. Before normalization of its image, the value at z_y is

\[
 F(z_y)=3z_y+2^{-h_y}.
\]

For z_x<z_y, an order reversal F(z_x)>F(z_y) requires h_x<h_y. Put
k=h_y-h_x and d=y-2^k x. Then d is a positive odd integer, and the
reversal is equivalent to

\[
 3d<2^k-1. \tag{1}
\]

Indeed, after multiplication by 2^(h_y), the comparison is between
2^k(3x+1) and 3y+1. Integrality now gives k>=3, hence y>8x. This is
the use of ordinary integers; the argument fails for arbitrarily small
positive rational d. Equality in (1) would give identical odd successors,
which is impossible for two distinct states of one cycle.

Thus a cycle of largest-to-smallest value ratio below eight has no
reversals, and its F-values are strictly ordered by its z-values.

## Rank rotation when no reversal occurs

The following also holds for an arbitrary spread if there are no reversals.
For any state, integrality and oddness give

\[
 3a<F(z_y)<6a.
\]

For the upper bound, y<2^(h_y+1)a and oddness imply
y<=2^(h_y+1)a-1, so F(z_y)<=6a-2^(1-h_y). The lower bound follows
from z_y>=a and the positive forcing.

Consequently normalization back to [a,2a) divides F by either two or four.
Write the exponent of this division as

\[
 d_y=e_y+h_{T(y)}-h_y\in\{1,2\}.
\]

Strict order of F puts all d=1 inputs before all d=2 inputs. The d=2
images lie below 3a/2, and the d=1 images lie above 3a/2. Since the actual
successor is a permutation of the same z-set, it is therefore a cyclic
shift by b, the number of d=2 inputs, in increasing z-rank. Primitivity
implies gcd(K,b)=1. Summing the d_y gives

\[
 E=K+b,\qquad \gcd(K,E)=1. \tag{2}
\]

The adjusted exponent word is the mechanical coding of this rank rotation:
in rank j, d=2 exactly when j+b>=K. This conclusion concerns the adjusted
exponents d, not the original exponents e.

In particular every primitive positive integer cycle of spread below eight
must have this normal form. More generally, a cycle without the normal form
has the explicit pair (1). This separates two remaining cases without
discarding their common ordinary integer states.

## What integer normalization actually preserves

Set H=max(h_y) and u_y=2^H z_y, so all u_y are ordinary integers in
[2^H a,2^(H+1)a). Since y is odd,
v_2(u_y)=H-h_y. The exact rows become

\[
 3u_y+2^{v_2(u_y)}=2^{d_y}u_{T(y)}. \tag{3}
\]

The forcing in (3) depends on the same actual integer u_y. Replacing it by
one is invalid whenever H>0: at the minimum original state it is 2^H.
The unit-offset narrow-spread theorem cannot therefore be applied directly
to this normalized set of ratio below two. For spread below eight the
forcing values belong to {1,2,4}, but their dependence on the integer states
remains essential.

The arithmetic tests preserve the specified controls. The 5x+1 cycle
(13,33,83) normalizes to (52,66,83), with forcing (4,2,1) and adjusted
exponents (2,2,3); its rank permutation is a rotation. The 3x-1 cycle
through 17 likewise has a rank rotation after normalization, with negative
state-dependent forcing. Thus rank rotation alone excludes neither control;
an exclusion would still need the positive sign, multiplier three, and
literal original unit forcing together.

The offset-59 cycle (217,355,281,451,353,559) has spread below eight but
does have a reversal. Its normalized integer values are
(434,710,562,451,706,559), and its forcing terms are
(118,118,118,59,118,59). Dividing the original values by 59 gives a
positive rational unit-offset cycle with the same reversal. These exact
rows show separately why unit forcing and ordinary integrality are needed
for the no-reversal conclusion.

## Remaining links and the failed direct repairs

To use this reduction for whole-cycle exclusion, one would have to exclude
all positive integer configurations of (3) with a rank rotation and also
handle the explicit inversion pairs (1). Neither implication is proved.

An inversion is not locally forbidden on integer trajectories: x=5,y=41
gives k=3,d=1 and 3d<7. Their normalized inputs are 5 and 41/8, while
their F-values are 16 and 31/2, respectively. The extra condition would
have to use closure of one finite orbit.

Nor can a reversal be removed merely by swapping successors while retaining
the values. Each ordinary odd integer has exactly one odd successor under
the fixed 3x+1 map. Any valid reduction to a different matching must construct
different ordinary integer states and verify all their incoming and outgoing
rows; none is constructed here.

The two direct repairs therefore stop at exact points: dyadic compression
changes the forcing to (3), and reordering edges loses the actual matching.
The binary-prefix criterion is available for a stronger argument, but it
does not supply such an argument by itself.
