---
name: research/g0_cycles/dyadic_hole_lifting/failed_suppliers
desc: "Exact failure points for gap forcing, local crossing information, forest ranks and extensions of short-return arithmetic."
tags: []
sources: []
created: 2026-10-26T16:17:53Z
updated: 2026-10-26T16:17:53Z
---

# research/g0_cycles/dyadic_hole_lifting/failed_suppliers

***

These tests concern the uniform induction step in the
[[research/g0_cycles/dyadic_hole_lifting/_index|literal hole-return sketch]].
They rule out the stated suppliers, not every use of forests, carries
or entropy. The full ordinary integer graph remains the open object.
The [[research/g0_cycles/dyadic_hole_lifting/evidence/_index|local evidence]]
retains the exact finite witnesses below, together with the complete
H=0,...,12 first test and the four affine control cycles.

## The signed gap chain reconstructs the original rows

Assume a primitive normalized cycle has increasing vertices
U_0<...<U_{K-1}, literal forcing f_j=lowbit(U_j), and successor rank
pi(j)=j+b modulo K, where b is the number of normalization exponents
d=2. Both branches occur. Set g_j=U_{j+1}-U_j, a=b-1 and z=K-b-1.
The K-1 adjacent gaps form one chain from a to z, omitting the input
seam z. The internal and seam equations are

\[
 2^{d_j}g_{j+b}=3g_j+f_{j+1}-f_j,
 \quad Q_0=4U_0-2U_{K-1}=3g_z+f_{z+1}-f_z>0,
\]
\[
 8g_a=3Q_0+4f_0-2f_{K-1}.
\]

Indices in the internal equation are reduced modulo K and neither
side crosses its omitted seam. The K-2 internal steps have total
normalization exponent E-3. If C is their signed affine carry, then

\[
 2^{E-3}g_z=3^{K-2}g_a+C,
\]
\[
 (2^E-3^K)g_a
 =9C+2^{E-3}\{3(f_{z+1}-f_z)+4f_0-2f_{K-1}\}.
\]

This is an exact rearrangement, not a contraction law. To see the
converse, recover U_0=sum(g)+Q_0/2 and then all U_j. The internal
differences make the original row residual constant within each
branch. The first seam equates the two constants; the second gives
twice one constant minus the other equal to zero. Both vanish.
The remaining requirement is that the reconstructed vertices be
positive integers and f_j=lowbit(U_j). No sign control of the
forcing increments has been proved.

A proposed homogeneous pair-gap expansion fails on the two rational
cycles

\[
 U=(503,761,574,874,662)/13,\qquad
 V=(581,878,665,1004,766)/13.
\]

Their literal lowbits are (1,1,2,2,2) and (1,2,1,4,2), and both
use d=(1,2,1,2,2). Their gap sequence is (6,9,7,10,8), positive,
integral and periodic. All values fit in a common interval of ratio
less than two, but they straddle 64 and do not fit one common dyadic
annulus. Thus this only defeats an interior pair-gap argument that
omits the global placement and seams. A repair must control the
signed forcing with its arithmetic labels, not discard it.

## Local crossing data admit exponentially many layer words

For a length-L exponent word e with total E and affine carry C_e,
its exact odd entrance cylinder is

\[
 x\equiv(2^E-C_e)3^{-L}\pmod{2^{E+1}}.
\]

This makes every intermediate exponent exact. For example, if a
prescribed intermediate value became nonintegral, its negative
2-adic valuation would decrease on subsequent steps; if it became
even, the next positive prescribed division would make it
nonintegral. Neither can end at the odd integer required by the
cylinder. This also follows by reversing the successive odd steps.

Take all words e=(2,...,2,v_1,...,v_p) with p initial twos and
v in {1,2}^p. They share x=1 modulo 2^{2p+1}. Choose a common
leading mantissa away from the finitely many homogeneous carry
thresholds, and at arbitrarily large H choose one representative
from each cylinder within 2^{4p+1} of that mantissa times 2^H.
Their normalized real arc can be arbitrarily narrow. For these
bounded-length paths, normalized maps converge uniformly to the
same homogeneous rotation, so their top-carry word D is common.
But beta_{t+1}-beta_t=D_t-e_t, yielding 2^p different layer words
of actual positive integer trajectories.

The exact p=8,H=84,mantissa=3/2 test has 256 distinct layer windows,
one carry word, residue 1 modulo 65536, and normalized arc width
23/144115188075855872. Its entrance extrema are
29014219670751100192948225 and 29014219670751103279955969.
These are different integer trajectories, not windows on one
closed integer cycle. The failed supplier used only local crossing
information; a repair must add shared cyclic closure or another
growing arithmetic constraint.

## Old forest topology does not order the new edges

The old component of a hole h consists of all odd starts below 2b
that reach h before exit. Several natural forest quantities fail:

| H and return | Source component | Target component | Consequence |
| --- | --- | --- | --- |
| 4, 27→41→31 | {27} | {31} | Same shape; minimum increases |
| 5, 55→83→125→47 | {55} | {27,31,41,47} | Minimum decreases; size and depth increase |
| 6, 91→137→103 | {91,121} | {103} | Size and depth decrease |
| 9, 859→1289→967 | {859} | {967} | Same shape even prime to three |

The nontrivial old paths in the middle rows are 27→41→31→47 and
121→91. Thus size, height, depth sum and layer-count vectors do
not provide a strict uniform order.

The singleton obstruction is uniform. For sufficiently large b=2^H,
choose h=91 modulo 96 in
3b/2<h<(16b-5)/9. Then h and P(h) are old holes, both 1 modulo 3
and above 3b/2. An odd predecessor of y=1 modulo 3 has least
possible exponent 2, hence is at least (4y-1)/3>2b. Both old
components are singletons. This defeats shape-only strict ranks,
including vertex-layer counts, but says nothing against the full
arithmetically labeled forest.

## What adding R changes

With P(h)=(9h+5)/8 and R(h)=(27h+31)/32, actual returns at H=8
include 347→521→391, 379→569→427, and 467→701→263→395.
Ordered sources 347,379,467 have targets 391,427,395 and two
circular descents. Thus the complete defined return map is not one
increasing circle map. This path witness does not refute an ordering
assertion restricted to a closed cycle.

The repaired hypothesis 4 min(h)-3 max(h)>=3 does force rotation
on a closed P/Q/R set; the proof and its exact integer consumer are
in [[theory/g0_cycles/L2281_sparse_decorated_return_exclusion/_index|L2281]].
But rotation does not make a common binary suffix a common decorated
suffix, as the guarded 105-return construction in
[[theory/g0_cycles/L2282_guarded_rational_return_controls/_index|L2282]]
shows. Full cyclic conductor congruences are equivalent by exact
transport and cannot be counted as independent constraints.

Convex carry completion was tested first in the true three-step
case and then failed at four steps, with a false integer edge of
carry 77. Even first-moment balance on genuine integer edge support
can create a false self-loop. These constructions and the exact
common-lattice repair are retained in
[[theory/g0_cycles/L2283_convex_return_completion/_index|L2283]].

The surviving repair uses identical decorated contexts of one
integer cycle to force 3-adic spacing, as explained in
[[research/g0_cycles/dyadic_hole_lifting/context_complexity|the context consumer]].
The unresolved supplier must cover arbitrary return words and either
prove sufficiently low context complexity or provide a different
integer-specific decrease. Geometry, unlabeled forests and independent
congruence rows have not supplied that step.
