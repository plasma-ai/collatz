---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_sources
desc: "Complementary ordinary-mode controls, a finite crossing escape and the nonzero switch charge identify what a joint unit argument must retain."
tags: []
sources: []
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T12:05:14Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_sources

***

Use the source coordinates of
[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900]].
The goal is the
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|ordinary unit supplier]],
with both modes from one complete source. The controls below
exclude specific relaxations, not all simultaneous corrections.

## What the target cell does and does not imply

For fixed (t,a), the target cell consists of the positive t-words v
with D|rho(v). It is independent of the particular source word.
Thus the supplier is equivalent to the assertion that an empty
target cell has no in-scope ordinary unit source. Under the
additional hypothesis excluding all relevant odd-period unit
cycles, every target cell is empty and the supplier becomes
in-scope source exclusion. Neither observation proves L526 or
rules out a conditional descent construction.

A rational control missing ordinary U need not force every proof
to transport its denominator to D. An ordinary integer inequality
may instead exclude that source geometry directly. Conversely,
rephrasing the target as a cell-existence question supplies no
new existence theorem.

## Ordinary integer crossings and their limit

A primitive source has U_i nonzero. Equality P_i=Q_i would give
ell_i=r_i by their odd 2-adic parts, hence h_i=0 and x_i=x_(i+t),
contradicting primitive period 2t. Antiperiodicity therefore forces
a sign crossing. Orient it as U_i=u>0, U_(i+1)<0. The forcing
then requires h_i=H_i>0, and
$$0<3u+1<2^{H_i}.$$
If U is ordinary, u is a positive odd integer, so H_i>=3.
This is a consequence of
[[theory/g0_cycles/L2128_maximum_selector_forcing_error/_proof|the ordinary crossing calculation in L2128]].
The displayed inequality also follows directly from the U recurrence.

The forcing-59, 149 and 151 unit rationalizations have maximum
height 2 and therefore cannot have an ordinary U. Their real
minima do not remove this integer obstruction. The ordinary-S
controls retained in the evidence are:

| forcing denominator | t | a | maximum H | positive half words, all nonintegral |
|---:|---:|---:|---:|---:|
| 59 | 3 | 5 | 2 | 6 |
| 2741 | 9 | 17 | 4 | 12870 |
| 149 | 13 | 21 | 2 | 125970 |
| 49 | 11 | 19 | 5 | 43758 |
| 151 | 5 | 9 | 2 | 70 |

Each full source at its displayed forcing is ordinary, primitive,
positive, and has changing height. Its unit rationalization has
ordinary S and nonordinary U. The full word is retained in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact inputs]].

The ordinary-U projection is not confined to the small forcing
range even at height at most three. The pair of positive odd
initial values (438649,54831), with exponent words

    e=(2,1,2,1,1,1,1,1,2,1,1,1),
    f=(1,1,1,2,2,1,1,1,1,2,1,1),

has normalized states starting at (h,U)=(3,1) and then

    (2,-1),(2,-3),(1,-3),(2,-5),(3,-9),(3,-17),
    (3,-29),(3,-47),(2,-37),(3,-57),(3,-89),(3,-137).

Every edge is an ordinary literal unit edge. The final odd pair
is (7114175,889289), so this is a nonclosed finite path. It refutes
small-range confinement for finite ordinary segments, not a bound
that also uses complete source closure.

Indeed the necessary projected graph has the entire channel
$$ (h,U)=(1,-u)\longmapsto(1,-T(u)),\qquad
\alpha=e=f=\nu_2(3u+1) $$
for every positive odd u. The projection has not reduced the
dynamics to a uniformly small state set. No unbounded-reachability
claim from the displayed seed is made.

## The complementary ordinary-U controls

[[theory/g0_cycles/L7904_ordinary_u_denominator_descent/_index|L7904 refutes denominator descent from ordinary U alone]].
The denominator-125 and denominator-251 positive rational unit
sources have all U_i integral, all S_i of denominator d, and
denominators entirely supported on D. Their minima are 899/125
and 1445/251, respectively. Their same-forcing half cells are
empty by a complete finite census of all possible odd minima,
bounded by 6220 and 7985.

These are complementary to the ordinary-S controls. Full
M-integrality, bounded height and a large real minimum do not
replace the missing ordinary S. They do not prove statistical
independence of the modes, or forbid using them jointly.

## Switch charges retain both endpoints

For boundary q_i in {0,H_i}, let J be the maximal switch intervals
defined in [[theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_index|L7903]].
At the actual forcing d, its exact identity is
$$dN(q)=D Q_0-I,\qquad
I=3^t\left(U_0+\sum_{[k,k')\subset J}
(\widehat U_{k'}-\widehat U_k)\right).$$
Every legal boundary target of a primitive source has I nonzero.
Successful integrality asks for a nonzero multiple of D, not I=0.

The ordinary forcing-2617 source with word

    (3,1,1,2,1,2,1,3,2,3,1,3,1,1,1,1,2,1)

has (t,a,D)=(9,15,13085). The boundary choice
q=(0,0,0,0,0,0,0,1,0) gives the internal interval J=[7,8) and
v=(3,1,1,2,1,2,2,2,1). Its exact data are
$$dN=258206305=D\cdot19733,\qquad
\Phi_d=46150795/6561,\qquad I=138452385=D\cdot10581.$$
All target equations are ordinary, positive and exact; the
primitive ranks decrease from (18,30) to (9,15), with no common
odd value. Yet U_8=-5234 is 7851 modulo D. Thus an internal
switch cannot be replaced by the one-endpoint test D|U_8.
The other endpoint and the original U_0 term are essential.

For a prefix J=[0,k), Phi_d=Uhat_k. A safe general estimate is
$$\max_i|U_i|<2^{H_{\max}}(3/2)^t\le2^a(3/4)^t$$
in unit scale, since H_max<=a-t and each rotated alpha prefix
is at most a-t+j. In any cell where the last bound is at most D,
a nonzero ordinary U cannot satisfy the prefix divisibility test.
This does not bound a sum of several switch endpoints, and supplies
no general multi-switch existence or exclusion result.

The correction to seek is therefore a simultaneous nonzero charge
using both ordinary modes. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction|finite correction procedure]]
implements that acceptance condition while keeping its open
nonemptiness step explicit.
