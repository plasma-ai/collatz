---
name: research/g0_cycles/normalized_quotient_coupling/transport
desc: "Closed additive relations, delayed literal exits, adaptive packets and a tested four-way binary compression."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# research/g0_cycles/normalized_quotient_coupling/transport

***

## A closed native relation and its carries

Four blocks of common length ten and total sixteen have contents

| Block | rho |
|---|---:|
| 1122122221 | 168737 |
| 1121222221 | 160961 |
| 1211222221 | 169709 |
| 1212122221 | 177485 |

Their alternating content sum is zero. Concatenate them in the displayed
order. The primitive source has K=40,A=64,D=6289078614652622815,
G=124585,c=50480223258439. All boundary cuts have preceding depth zero.
Writing r=3^10/2^16, block closure gives
S_odd=r S_even+(rho_0+rho_2)c/2^16 and
S_even=r S_odd+(rho_1+rho_3)c/2^16. Therefore S_even=S_odd.
The corresponding normalized quotient relation is

    u_0+u_8=u_4+u_12,
    (u_0,u_4,u_8,u_12)=
    (635034873865397,634664648112773,631336270297595,631706496050219).

This defeats additive dissociation for all primitive native sources.
[[theory/g0_cycles/L12666_native_unit_gcd_dissociation/_index|The exact
G=1 theorem]] explains the boundary: this source's zero-sum dual vector
has reduced common denominator exactly G, not one.

The two-point boundary mean in c-units is 169223/6487. Its literal
trajectory begins

    169223/6487 -> 128539/6487 -> 49013/6487,

with exponents 2,3. It leaves the binary language at the second step.
Applying the literal 3x+c map directly to the four quotients also breaks
their signed relation, with residual 416503971702. Ordinary local branch
preservation fails already at one-row seeds 3,7: their mean 5 has exponent
four. Neither local failure refutes a closed ordinary selection theorem.

The following-depth counts of the four normalized rows do balance. Their
sums are w_1=555338628936,w_2=-138834657234, giving carries
h_1=138834657234,h_2=0. Here v2(h_1)=1,v3(h_1)=8, and
strip_6(h_1)<c/10^6. Thus the carry construction repairs this particular
source where averaging did not. The shared inputs also retain five
two-switch constructions with K=40,68,184,340,648. At K=184 the raw
carry exceeds 15c and at K=648 it exceeds 4*10^9 c, while stripping
still gives a value below c. Raw smallness is therefore false for this
native family; stripped smallness is not proved uniformly.

## Arbitrarily delayed failure of midpoint transport

For any L>=0 prepend 2^L to each of the four blocks above and concatenate.
The source has K=4(L+10),A=4(2L+16). For L>=6 the four long two-runs
mark the boundaries uniquely; their distinct block labels prove
primitivity. The finitely many smaller L are checked directly. The
alternating content, phase and quotient relations persist.

Put D_L=2^(2L+16)-3^(L+10). The block-boundary mean in c-units is

    y_0=[3^10(4^L-3^L)+4^L*169223]/D_L.

After its common prefix 2^L it is

    y_L=1+162736*3^L/D_L=1+16a,
    a=10171*3^L/D_L=1 mod4.

These rational residues are defined because the denominators are odd.
Thus y_L=17 mod64 and its next two exponents are 2,3. The initial
prefix is genuinely literal: the source phases agree in the dyadic
cylinder through 2^L and their following common one, leaving the required
extra bit after averaging. The mean begins 2^(L+1),3, although each
source block has a one immediately after 2^L.

At the four cuts after the prefix, preceding depth is L. Their normalized
quotient midpoint has c-unit value 81368/D_L, is an integer at native
forcing, and has v2 exactly three. It is not an odd normalized quotient.
The formula proves the family; exact tests at L=0,...,6,12,30,100 check
its implementation and all source seams.

The same failure survives large normalized minima. Let P be the mechanical
296-letter word of total 469, rotated just after its first one so that it
ends in one. Prepend P to each of the four blocks. This primitive
K=1224,A=1940 source has min(u)>139c and min(X)>67870c. Its mean
follows P then has exponents 2,3; all 298 tested mean phases exceed
68799c. At the four following cuts the quotient midpoint still has v2=3.
The exact word is retained. Its nonzero carry strips below c/10^148.
The four common interior cuts at phases 3,309,615,921 instead give a
nonzero balanced relation with common current s=2 and following s=3,
but every carry is zero. Zero and smallness are different obligations.

## Adaptive packets

For each actual pair (a,b)=(s_j,s_(j+1)), take every subset of at least
two distinct source cuts of that type. Retain its mean U if it is integral,
odd, U=-c mod3, and v2(3^a U+c)=2b-1. It supplies the normalized edge

    (a,U) -> (b,(3^a U+c)/2^(2b-1)).

Successors may use any retained packet, with new constituents and size.
A graph cycle would give a literal binary cycle with strictly smaller
maximum: c+2*3^(a-1)U is a strict mean of distinct same-depth source
cuts. The identity 4^b V=3(c+2*3^(a-1)U)-c and oddness of V recover
the intervening one followed by b-1 twos. At every intervening phase the
same positive weights average actual source phases, since the constituents
share that block word; these intermediate values also have smaller maximum.
This makes the consumer valid
under least-maximum ordinary binary countercycle selection.

The complete distinct-subset graph on the K40 source has four states,
one internal edge and no cycle; all edges have an exit rank at most two.
The delayed versions L=1,6,12,30 also have acyclic complete graphs in
this class. A separate raw-phase search permitting packet sizes two
through five gives 12955 means and no cycle. This latter result is bounded
by packet size. Neither test exhausts arbitrary rational weights or
repeated constituents. The construction permits repartitioning and so is
not rejected merely by fixed-weight synchronous mixing rigidity.

A separate first test permits repeated constituents and positive rational
weights with a common denominator at most four, still within one actual
depth pair and with at least two distinct constituents. All 40 eligible
multiset supports on K40 give 18 admitted states and five internal edges;
the resulting graph is acyclic. Larger denominators remain untested by
this bounded calculation. It supplies a concrete starting test for a
weighted-packet repair, not an obstruction to all rational weights.

## A four-way literal repair

[[theory/g0_cycles/L12667_binary_content_midpoint_rigidity/_index|Binary
content has no nontrivial midpoint within a fixed cell]], by backward
mod-three induction. Four-way content averaging escapes this obstruction.
The blocks 1112222221,1121222221,1211222221,1221122221 all begin and
end in one, have cell (10,16), and have contents
155129,160961,169709,189149. Their mean content is 168737, the content
of 1122122221.

Their primitive concatenation has K=40,A=64,G=1 and
c=6289078614652622815. Its boundary mean satisfies Y/c=168737/6487;
the four normalized quotients have odd integral mean
U=78649838540726688125, with Y=c+2U. The ten literal rows from Y
have precisely target word 1122122221 and return to Y.

[[theory/g0_cycles/L12668_equal_cell_content_compression/_index|The
general compression consumer]] proves ordinary descent if a source has
r equal-cell blocks with this content average and gcd(r,2^a-3^n)=1.
The supplier remains unknown. In particular a common-slope target cannot
have smaller period when gcd(K,A)=1: a'/n'=A/K forces K|n'. Simply
repeating the source does not overcome this obstruction.

## Both-depth range diagnostic

The exact `depth11611` word has K=11611,A=18403,q=4819,G=1 and
min(u)>251c. Its sixteen ordered depth pairs on {1,2,3,4} each occur
283 times, except (1,1), which occurs 574 times. In every class,

    (max u-min u)/(6c) > 2^(class cardinality).

The evidence checks the complete source and all sixteen inequalities.
Thus interval capacity at spacing six cannot by itself force a same-pair
subset collision on this fixture. This native example does not refute an
ordinary theorem, nor a refined residue, subcluster or source-window
argument. It identifies why retaining both depth sums by the same raw
range estimate is not a proved improvement of the one-depth theorem.
