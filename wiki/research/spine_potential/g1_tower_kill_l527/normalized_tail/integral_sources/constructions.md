---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/constructions
desc: |
  Primitive degree extensions, exact contact restrictions and finite paid rows with all inverse costs retained.
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/constructions

***

### Primitive degree extension and contact restriction

At fixed contact L, the inclusion

    Gamma(D-1,L) -> Gamma(D,L)

is primitive. Its quotient is the image of the integer map

    (A,B) -> (A_D,B_D) in Z^2,

and that image is torsion-free. Thus any integral basis of the old
source extends to a basis of the new saturated source. This proves
an algebraic extension statement, not a bound on the added rows.

The driver first computes the full new integer kernel. In its
coordinates, let E be the embedded old basis. A checked HNF change
satisfies U E^T=(I,0)^T, with U unimodular. Consequently C=U^(-T)
completes E to an integral basis. Its first rows are EXACTLY the
old source rows padded by zero, and its remaining rows are the new
directions. Both C and C inverse are charged. The added rows also
receive their actual complete original-source coefficient cost;
they are not treated as free inputs to a matrix-norm estimate.

The degree-padded old pair has exactly three times its former
cleared coefficient graph, with the inserted coordinates zero.
This identity is checked on both polynomial components, including
the original prefix. It is not a normal-cut inverse or a change of
the evaluated integer. New contact equations are then imposed by
the primitive one-equation restriction of the contact-restriction procedure below, and the
full original-source graph is reduced. For every reduction and
restriction, the forward and inverse unimodular norms are retained.

Finally, the integer evaluation image is formed from this full
source basis. A checked integral HNF transformation gives its exact
two-coordinate image basis and its source lifts, with both source
transformation norms and every lifted coefficient price recorded.
The image is NOT saturated inside Z^2. Replacing it by that larger
lattice would lose the very source restriction under examination.

### The tested updates and their prices

The operation was run across every adjacent degree from 8 through
80 on the h=4 ramp, with L_D=floor(19D/10)+1. Its original-source
map has o=e=0,d=1, so (n,N)=(D+1,L+1). There is no asserted integer
realizer for the infinite ramp. Escape is certified by two
independent evaluated directions or by the prime-three condition,
and all values remain forms at one prospective original integer Y.

| D | (n,N) | smaller original-source pair margin | residue-escaping row margin |
| --- | --- | --- | --- |
| 8 | (9,17) | 4.935268 | 4.935268 |
| 20 | (21,40) | 16.044152 | 16.827324 |
| 32 | (33,62) | 23.060158 | 25.697077 |
| 48 | (49,93) | 28.750010 | 28.750010 |
| 80 | (81,154) | 44.889726 | 44.889726 |

The exact seed-27 prefix is o=2,e=1,d=5,F_pre=z^2, the tail beginning
at state 31, and Y=28. The update was run across every adjacent
degree 8 through 48 on this ONE integer. Its final pair margins at
D=8,20,32 are -2.185286,-13.848627,-0.852657; the character margins
are 2.152472,-12.461604,-0.852657. The positive first character margin
is less than log2(28), so it excludes no actual bank. At D=32 one
returned direction is the exact root and the other has nonzero
integer value. At D=48 the image is rank one and no escaping pair
or character row is returned. Every returned original value is
checked against its actual source-tail precision. The seed-27
D=8,L=14 fixture and all 432 guarded shears are also rerun as the
driver's baseline controls.

The plain basis extension is extremely expensive. At h=4,D=80,
its forward/inverse coordinate norms have bit lengths 2065/3583;
the two raw new-direction prices have bit lengths 3689/1899.
This extension still has the old contact L=151; the following two
restrictions raise it to L=153. Its intermediate prices are not
substituted for the final-cut escaping-row prices in the table.
The subsequent reduction has norm bit lengths 3590/3553. The final
short rows above therefore cannot be justified by multiplying these
operator norms. This is a failure of that bound, not a refutation
of the explicitly constructed rows.

A concrete repair was tested: reduce the full new original-source
graph BEFORE completing the old basis. Then at D=80 the extension
norm bit lengths become 28/51, and the two added-direction prices
become 164/140 bits. The subsequent reduction costs 50/28 bits.
At D=32 those figures are 7/11, new prices 57/56, and reduction
11/7. This repair gives the same final paid margins in this test.
However its preliminary reduction has forward/inverse norm bit
lengths 287/1765 at D=80 (80/207 at D=32). All these costs are
retained. A cheap isomorphism from the unreduced kernel has not
been proved by displaying the smaller completed basis.

The exact evaluated HNF basis also demonstrates why its source lift
must be paid. At D=80 its forward/inverse source norm bit lengths
are 654/348, and its two lifted original-source margins are
-472.731102,-172.066168. Those are very different from the margins
of the selected short coefficient rows. No inexpensive two-number
image basis is being substituted for a source construction.

The polynomial-generator control was recomputed at the same
literal reset-source cut D=80,L=153: its missing index still has
901 bits and v2 equal to zero. The new operation works on the full
integer kernel throughout. The actual
pencil and translation controls described below supply no
asymptotic estimate and are not identified with this reset-source
kernel or its evaluation image.



## Contact restriction

At fixed degree, begin with all $B$ coefficients free at $L=D+1$.
If $K$ is a full integral source basis, the next equation is the column
$w=K(c_{L-j})_{j=0}^D$. A unimodular change $U$ sends $w$ to
$(g,0,\ldots,0)^T$. Its zero rows give the full next integer kernel.
This is exact because $U$ and its inverse are integral. The complete
weighted graph of $(A,B)$ is then reduced, again recording the two
coordinate changes. Products of these operator norms can be much larger
than the directly computed final row costs; no cofinal bound follows.

## Failed cheap source replacements

A rational two-row polynomial basis has degree sum $L$, so both rows of
degree at most $D$ certify rank two. Making each row primitive over the
integers does not give the entire bounded-degree integer source. For the
four-phase ramp, the exact indices at degrees 32, 48 and 80 have bit
lengths 47, 216 and 901, with binary orders 4, 2 and 0. The inverse
coordinate maps have denominators of bit lengths 24, 87 and 226.
These are actual source inclusions computed by exact coordinates, not
comparisons of determinants of unrelated spaces.

At $D=20,32,48,80,128$, direct full weighted-source reduction gives
smaller-pair margins 15.590928, 22.588387, 28.993434, 43.016940 and
66.259777 before the full original-prefix map. Direct unit-minor lifts
have best left-pivot margins 16.432228, 16.238773, 4.817119,
-29.130055 and -106.957689; right-pivot margins are 11.410176,
15.196570, 3.505703, -44.857992 and -138.715006. Degree-ordered
Hermite representatives give 16.222998, 21.474188, 0.070463,
-42.132297 and -135.870625. These are finite constructions, not minima.

The cofactor lift has a general coefficient-log bound $O(D^{3/2})$ on
a fixed ramp, from $O(D)$ rows with entries $2^{O(\sqrt D)}$. This
misses the linear bound SC. Primitive content improves finite instances
but no sufficient cofinal estimate has been derived.

Replacing the reset source by the cumulative source
$(1+f)/(1-z)=\sum_i2^{E_i}z^i$ removes the non-power-of-two coefficient
issue but not the tested cost problem. At degrees 32, 48, 80 the
primitive two-row polynomial construction has margins 20.492602,
3.954640, -42.371385; full weighted-kernel reduction gives
24.733898, 30.649134, 45.041640. Thus this algebraic replacement alone
does not supply the cheap basis.

For the persistent tape $d_0=2$, $d_j=2+j+(\operatorname{popcount}(j)\bmod2)$,
$g_j=1$, full-source pair margins at degrees 32, 48, 80 are
13.399756, 21.478744, 34.808851. This is a nonperiodic finite test,
not a supplier for arbitrary H1 or a positive integer realization.

## Actual-word pencil and local-module translation

The actual seed 837799 gives initial bank 104725. The six-row,
18-column source-annihilating pencil with indices $3+i+3k$ has source
rank six and a 12-dimensional integral kernel. An integral right change
and its integral inverse put the source into a zero-block form. Their
norm bit lengths are 255 and 313. The complete pencil's norm bit length
changes from 245 to 432. The common denominator is $2^{146}$.
Both directions of the coefficient cost are checked; the zero block is
not a cheap inverse into the reset-source module.

For the retained seven-row degree-six polynomial-image fixture, let
$\Delta=2^{3662}\Delta_{\rm odd}$ be its determinant. Choose a signed
representative $t$ modulo $\Delta$ with
$t\equiv0\pmod{\Delta_{\rm odd}}$ and
$t\equiv104725-7\pmod{2^{3662}}$. Polynomial translation and its inverse
are unimodular, preserve the index and move the protected local center
to 7. Both degree-six translation norms have bit length 29402.
The translated first toll fails the exact $(2^g-1)$ initialization rule.
This tests the separation between the local arithmetic module and an
actual reset word; it does not reject the actual smaller-image route.
The fixture is an explicit input, not a cofinal premise.

An independent small actual-word control shows that unit pivots modulo
three cannot be assumed at every cut. At $D=4,L=8$, the source prefix
$[1,2,0,4,8,0,16,32]$ has constraint matrix

$$
\begin{pmatrix}0&8&4&0&2\\16&0&8&4&0\\32&16&0&8&4\end{pmatrix}.
$$

Its rational rank is three and its rank modulo three is two; the odd
part of its maximal-minor gcd is three. The positive integer seed 26219,
depth two, bank 6555 realizes this finite prefix. No infinite positive
integer is asserted to realize the periodic extension of the word.

## Remaining input

The degree complements above are found using the full new kernel, and in
the repaired procedure its full weighted reduction. A cofinal bound on
their cost from the previous short source and the exact reset clock is
unproved. Neither the primitive extension theorem, the cofinal character,
nor a small quotient index fills that gap. The new contact restrictions
must preserve a sufficiently cheap escaping direction at the same cuts.
The [entry point](evidence/_index.md) retains the exact finite operations,
with original-prefix values and both transformation norms.
