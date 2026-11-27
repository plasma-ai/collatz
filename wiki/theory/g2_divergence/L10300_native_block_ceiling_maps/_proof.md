---
name: theory/g2_divergence/L10300_native_block_ceiling_maps/_proof
title: "Native bounded-run languages as guarded ceiling maps: argument"
desc: "Exact ordinary-source equivalences identify two complete approximate-multiplication maps and a third map on one invariant residue class."
tags: []
sources: []
created: 2026-10-28T22:53:06Z
updated: 2026-10-31T21:28:12Z
---

# Native bounded-run languages as guarded ceiling maps: argument

***

A guarded map is iterated only while the current state belongs to its
specified residue set; it stops otherwise. All infinite states in this
argument belong to one orbit of one ordinary integer. The published
approximate-multiplication definition is map (1.1), Section 1, p.1838 of
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas and Mossinghoff, Lower bounds for Z-numbers]],
Mathematics of Computation 78 (2009), 1837-1851,
[doi:10.1090/S0025-5718-09-02211-X](https://doi.org/10.1090/S0025-5718-09-02211-X).
The generalized Z definition is Section 2, pp.1839-1840. Only definitions
are used; no nonexistence theorem or present-status claim is imported.

## The first two maps

Native composition and the actual parity cylinders give

| word | native block map | starting cylinder |
|---|---|---|
| 110 | (9x+5)/8 | x=3 mod8 |
| 101 | (9x+7)/8 | x=1 mod8 |
| 11110111000 | (2187x+2363)/2048 | x=2031 mod2048 |
| 11110110100 | (2187x+2491)/2048 | x=1647 mod2048 |

The cylinders can be derived by lifting parity one bit at a time. The
evidence repeats this construction; integrality of only the block endpoint
is not substituted for its intervening word.

For the first pair put x=2g-5. In an infinite concatenation the endpoint
is odd, yielding g mod8 equal to 0 or 7, respectively. Substitution gives

    8g'=9g+e, e=0 for 110, e=1 for 101.

These are exactly the allowed residues of ceil(9g/8). Conversely an
infinite allowed run is strictly increasing, so after one fixed finite
shift x=2g-5 is positive. The table and the recurrence then realize every
block from that same positive integer.

The eleven-step words have common prefix 1111011. Lifting that prefix
forces x=111 mod128, hence x=128g-17. Substitution gives

    2048g'=2187g+e, e=0 for 11110111000, e=1 for 11110110100.

The residues are 0 and 221 mod2048 because 2187*221+1 is divisible by
2048. They give exactly the cylinders in the table. The reverse
construction is positive and uses the same g orbit throughout.

## GE_bin and the invariant class

The two native maps are

    128x'=243x+287 for 1101110,
    128x'=243x+251 for 1110110.

A preceding block forces x'=4 mod9. A following allowed block begins
with 11, forcing x'=3 mod4. Thus every interior start has x=36g-5.
Substitution gives

    128g'=243g-9+e,
    e=0 for 1110110, e=1 for 1101110,
    g=19 or 88 mod128, respectively.                 (1)

The corresponding x cylinders are 39 and 91 mod128, obtained by native
parity lifting. Thus (1) is the guarded offset ceiling map in the
statement. Its positive allowed states strictly increase. Conversely the
dictionary x=36g-5 is already positive for g>=1, and realizes all blocks.
Discarding the first original block for this existence equivalence does
not permit discarding it in a finite mass estimate.

Put h=115g-9. Then

    128h'=243h+115e, h=106 mod115,
    g=19,88 mod128 iff h=0,127 mod128.                (2)

Since 0<=115e<128, (2) is precisely ceil(243h/128) on that guard. Since
243=128 mod115, the class h=106 mod115 is invariant. The inverse
(g=(h+9)/115) is positive integral on exactly the stated class. No
termination equivalence on the other 114 residue classes is claimed.
An integer translation alone cannot remove the offset (it would require
115c=9); this does not obstruct the integer scaling in (2).

## Implication directions and coverage

[[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|L10297]]
proves from native composition that infinite positive concatenations in
these families diverge and belong to H2(3), H2(4), H2(3), respectively.
Thus L528 implies termination of all three maps in their stated domains;
nontermination of any one in that domain refutes L528. These families do
not cover arbitrary H2 orbits.

From the generalized Z definition, for 1<p/q<2 set

    g_j=floor(lambda(p/q)^j), e_j=qg_(j+1)-pg_j.

The fractional parts in [0,1/q) imply -1<e_j<2, hence e_j is 0 or 1.
After a fixed finite shift g_j is positive and follows the first or second
guarded map. This re-derives the needed arrows of L10297: termination of
the first two maps implies no Z_(9/8), respectively no Z_(2187/2048).
These are the cases S={0,7} and S={0,221} of Proposition 3.1 of Dubickas
and Mossinghoff (p. 1841); no source theorem is a premise.
No converse from generalized Z nonexistence to map termination follows.
The digit 115 in (2) is not this 0/1 digit, so no analogous Z_(243/128)
arrow is asserted here. There is no classical 3/2 reduction.

## Original finite fixtures

The ordinary source 61570880603 has six native GE blocks (42 rows).
Its interior h chain at times 7,14,21,28,35 is

    373393719296, 708864638976, 1345735213056,
    2554794193536, 4850117101791.

The last state is outside the guard. The sixth native block still belongs
to the complete mass test: x_42=2882392962394 and
(x_42+5)/36=320265884711/4. The last endpoint need not begin another
allowed block. Similarly the complete sources 106603 and 924287004271
have eight and four native blocks, but seven and three consecutive ceiling
steps. Their dictionary digit strings are 0110101 and 110; the GE
interior digits are 0000. These labels are fixed by the dictionaries above.

The complete sources eventually enter period 2, with preperiods 200,111,
and 291, respectively. The filter 1-s^2 supplies uniform comparison
energies 410,232,592. All original heads and final blocks remain in the
Schur tests. These source-specific finite prices prove no infinite
language exclusion. All three full exclusions remain open.
