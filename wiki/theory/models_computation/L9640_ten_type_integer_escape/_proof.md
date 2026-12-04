---
name: theory/models_computation/L9640_ten_type_integer_escape/_proof
desc: "Exact argument, coefficient costs, scope and controls."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9640_ten_type_integer_escape/_proof

***

For a nonempty exponent word W, use the native affine map
f_W(x)=(3^{|W|}x+B_W)/2^{sum W}. Its numerator is defined by
B_empty=0 and B_(W,e)=3B_W+2^{sum W}. Write T_W=2^{sum W},
Q_W=3^{|W|} and D_W=T_W-Q_W. A complete source of positive
conductor D has rotations x_i=rho_i/D with the original, unreduced D.

Block numerators and joint windows have the definitions in [[theory/models_computation/L9638_joint_source_energy_congruences/_index|L9638]].

For an entire alphabet of type (k,a), unit weights at r=0 depend only on the
block U, not on its neighbors. All its strict joint windows contain t=0 in
the following exhaustive finite tests; no block has zero absolute class.

| (k,a) | Alphabet size | Common interval |
| --- | ---: | --- |
| (3,5) | 6 | (-2,18) |
| (4,7) | 20 | (-7,6) |
| (5,8) | 35 | (-6,72) |
| (6,10) | 126 | (-6,34) |
| (7,12) | 462 | (-8,95) |
| (8,13) | 792 | (-7,100) |
| (9,15) | 3003 | (-9,102) |
| (10,16) | 5005 | (-7,94) |

Therefore the joint consumer excludes every cyclic word in the UNION of
these alphabets, with arbitrary interleaving, as well as each individual
alphabet. Pure repetitions are included because the zero classes are absent.
This is a finite-alphabet statement, not arbitrary-source coverage.

For comparison, relative unit-weight windows had gaps -2048/295 and
-21477/1909 at (6,10) and (7,12). At their midpoint choices one must remove
11 and 73 offending ordered pairs, respectively, to recover the relative
common window. The (7,12) alphabet has four integer-difference collision
pairs. These explain why common scalar rescaling or longer relative
lookahead alone cannot repair the whole alphabet.

**False: every contracting thin type has a common absolute r=0 center.**
Both of these are exact ordinary 17-step paths of total exponent 27:

    257 -> 263:
    (2,2,2,3,2,1,1,1,1,2,2,1,2,1,1,2,1),
    235 -> 233:
    (1,2,2,1,1,2,2,3,1,1,1,1,4,1,2,1,1).

The first block's window is (260,263358151), the second's is
(-263357657,234). A center would require t>260 and t<234. These are
finite ordinary paths, not cycles. They refute the one-center policy for
the full alphabet while leaving complete cyclic exclusion open.

## Whole-source repair: follow the bad integer candidates

For fixed (k,a), the largest block fixed point is

    P_max(k,a) = B_(a-k+1,1,...,1)/(2^a-3^k).             (P)

Moving one unit of exponent left increases every affected numerator term,
so the numerator in (P) is maximal. Any cyclic source built from contracting
blocks stays in the interval between their least and largest fixed points.

At t=0 a bad ordinary edge must be a strict rise x' > x. A negative odd
integer remains negative under 3x+1, and a contracting positive-offset block
increases it, which decreases its square. Positive rising x is below its
block's fixed point, hence below P_max. Bad integer seeds can therefore be
enumerated over a PROVED finite positive range, retaining their actual futures.
Fixed integer points must be checked separately: an all-zero block walk
does not contain a rising edge.

For (12,20), P_max=17965567/103427. The 87 positive odd seeds in its range
contain no rising seed and no fixed integer seed, which supplies its r=0
exclusion without enumerating the whole alphabet.

For (17,27),

    P_max = 88068513601/5077565,  floor(P_max)=17344.

All 8,672 positive odd seeds in this range were checked. There are no fixed
integer seeds. The complete rising list, shown as start -> end, is

    165->167, 171->175, 231->233, 257->263,
    259->263, 387->395, 389->395, 391->395,
    437->445, 581->593, 587->593, 589->593.

The first eight leave type (17,27) at the next block. The last four allow
one further block, then leave. Thus there are at most two consecutive
allowed blocks starting at a rise. Joint lookahead r=2 excludes every
nonzero bad difference for the whole alphabet. Together with the separate
fixed-point check, this excludes every cyclic concatenation of type-(17,27)
blocks, uniformly in the number and arrangement of blocks.

**Variable interleaving, proved with finite evidence.** Allow the eight
types in the preceding table together with (12,20) and (17,27). The
eight tabulated types and (12,20) have no rising ordinary edge. Any ordinary
cycle would have a rise of type (17,27), unless every cut were fixed, which
the fixed-point checks exclude. Start at the successor of each of the 12
rising seeds and follow EVERY allowed type using its actual native integer
trajectory. All the block fixed points are at most the displayed P_max.
The complete reachable graph is the following; labels are (k,a).

| Integer state | All allowed outgoing edges |
| ---: | --- |
| 167 | none |
| 175 | (5,8) -> 167 |
| 233 | (6,10) -> 167 |
| 251 | none |
| 263 | (4,7) -> 167; (5,8) -> 251 |
| 283 | none |
| 319 | none |
| 377 | (3,5) -> 319 |
| 395 | (4,7) -> 251; (5,8) -> 377; (6,10) -> 283; (8,13) -> 319 |
| 425 | none |
| 433 | none |
| 445 | (3,5) -> 377; (4,7) -> 283; (5,8) -> 425; (6,10) -> 319; (17,27) -> 433 |
| 479 | (10,16) -> 433 |
| 577 | none |
| 593 | (4,7) -> 377; (6,10) -> 425; (7,12) -> 319; (8,13) -> 479; (17,27) -> 577 |

Every edge strictly decreases its source state. The longest allowed run,
including the initial rise, has three blocks; examples are
437->445->377->319 and 581->593->377->319. No cycle can contain a rise.
Consequently every cyclic word parsing into this ten-type union is
nonintegral. Equivalently r=3 joint lookahead has a uniform center t=0 on
this full variable grammar, with its zero cases separately excluded.

This is a complete finite graph certificate, not samples of long interleavings.
For any word it covers, use a cut value a <= P_max and an exponent-one unit
to compile the literal vector above: support <=3, mass <=5 P_max+6, height
<=3 P_max+4, and 0<|N|<D with the ORIGINAL conductor. Every allowed type
has a<2k and hence contains an exponent one.

The finite graph is the finite tested repair that retains both absolute
integrality and actual continuation after a common-center failure. Extending
it by merely enumerating bigger alphabets is not a universal argument.
