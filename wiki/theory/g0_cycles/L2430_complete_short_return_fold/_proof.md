---
name: theory/g0_cycles/L2430_complete_short_return_fold/_proof
desc: "Exact residue classes, incident-row identities, group separation, rank rotation, and a minimum-to-width comparison."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2430_complete_short_return_fold/_proof

Use the [statement's](_index.md) notation. Every vertex is from the one
primitive ordinary source specified there. D below always means physical
D=(1,2,2), except in a subscripted name for an auxiliary row.

## Rows and the high vertices

Direct composition gives the following rows and necessary residue classes.
The residues are those of literal returns, including their exact valuations.

| Return | U row | U residue |
| --- | --- | --- |
| P | 9U/8 | 0 mod8 |
| Q | (27U+11)/32 | 15 mod32 |
| D | (27U+12)/32 | 28 mod32 |
| R | (27U+14)/32 | 22 mod32 |
| V | (81U+10)/64 | 22 mod64 |

The last row is the composition A then B, with carries 10 and -10
on 9/8 rows. Every inserted B input is 26 mod72. The physical hole
sources have residues 0,4,6,7 mod8; therefore all inserted vertices
are distinct from them. The affine insertion is injective.

Every original hole satisfies U>=b/3+7/6 and U<=b/2. All up rows
increase on this domain. Consequently the maximum z is a Q,D or R
source, and the table gives z<=b/2-4. If T=(8z+10)/9, every up input
is at most T, every down output is at most (27z+14)/32<T, and every
A output is a B input at most T. Thus a vertex above T is a down
source with predecessor P or B, and no two such vertices are adjacent.

## Integral replacement and distinctness

For a high source U of type t, put u=(3U+delta_t)/4. Its replacement
up row and residue are:

| t | delta_t | u residue | new up carry beta_t |
| --- | --- | --- | --- |
| Q | -1 | 11 mod24 | 5 |
| D | 0 | 21 mod24 | 3 |
| R | 6 | 18 mod24 | -10 |

If the old down carry is c_t, then beta_t=(c_t-9delta_t)/4. Hence
9u+beta_t=8 times the unchanged successor. The incoming row becomes

    (27x+8delta_t)/32       if its old type was P,
    (27x+8delta_t-30)/32    if its old type was B.       (1)

These identities preserve both incident equations, including their
integer endpoints. The new Q and D values have residues 3 and 5 mod8.
The new R values have residue 2 mod8 and 0 mod3, whereas an inserted
B input has residue 2 mod8 and 2 mod3. These classes are disjoint
from the old holes and from each other. Each replacement is injective
within its type, so all n folded vertices remain distinct integers.
All replacement rows have the indicated strict direction on this domain.

## Order within the two row groups

Write an up input as 8j+r and its output as 9j+o_r. The possible
(r,o_r) pairs are

    (0,0), (2,1), (3,4), (5,6), (6,8).

The up map is strictly increasing within each block and between blocks.
For down inputs 32j+r the output is 27j+o_r, with pairs

    (0,0), (10,9), (15,13), (16,15), (18,14),
    (22,19), (24,20), (26,21), (28,24).

The apparent inversion at residues 16 and 18 cannot occur in one
32-block. The full predecessor classes for P leading to Q,D,R are
184,224,48 mod256, and for B leading to Q,D,R they are
242,26,106 mod256. Thus the residue-16 input has j=1 mod8,
whereas the residue-18 input has j=7 mod8. Between distinct blocks
the output offset range 24 is less than 27. The down map is therefore
strictly increasing on the actual domain as well.

## Separation of inputs and outputs

The up inputs are retained P,A,B inputs and new folded vertices. Their
respective upper bounds are 8T/9, (8T-10)/9, (8T+10)/9 and
(3z+6)/4. The last is at most (8T+10)/9. Hence every up input is
at most (64z+170)/81<=(32b-86)/81.

A retained down input has a hole as its output and is at least
(32b+70)/81, so exceeds every up input. A P input whose successor
was folded is greater than 8T/9. This exceeds the P and A bounds,
and exceeds (3z+6)/4 since 13z>166. Against a retained B input,
9x_B-10<=8T<9x_P gives x_B<x_P+10/9; their respective residues
2 and 0 mod8 then force x_B<x_P. A B input whose successor was
folded is greater than (8T+10)/9. This proves that every up input
is below every down input.

Retained down outputs are at most (27T+14)/32<=3b/8-13/8.
The other down outputs are new folded vertices, at most
(3z+6)/4<=3b/8-3/2. Retained P outputs are at least
3b/8+21/16; retained A and B outputs are larger. It remains to compare
these down outputs with a new up output y=(27U+c_t)/32, U>T.

A retained down output comes from an old input at most T and is
smaller than y by the original down-order table, whose offsets are
13,19,24. For a folded down output u=(3U_1+delta)/4,

    32(u-y)=24U_1+8delta-27U-c_t
      <24z+48-(24z+30)-11=7.

Since u and y are distinct integers, u-y<1 forces u<y. This is the
step that uses ordinary integer spacing directly in the order proof.
Thus every down output is below every up output.

## Rank rotation, period totals and slope

There are c down inputs, occupying the top c ranks, and their outputs
occupy the bottom c ranks. Both groups preserve order. Therefore the
successor rank is i+c mod n. The expanded, folded source is one cycle,
so gcd(n,c)=1. A high fold exchanges one up row and one down row;
it preserves c. Counting P,Q,D,R,V before the operation gives

    K=2n+c, A_tot=3n+2c.                              (2)

The positive cycle defect is

    0<Lambda=A_tot log2-K log3<K/(3m).

Since 2^84<3^53, positivity and (2) imply c/n>9/22.
For the upper bound, the minimum estimate below gives m>=192.
If c/n>=1/2, then

    Lambda>=(n/2)log(256/243)>13n/512,

using log(1+x)>x/(1+x). But K<=3n gives Lambda<n/m<=n/192,
a contradiction. Hence c/n<1/2. In particular the binary row word
is mechanical with no consecutive downs and no three consecutive ups.
The [complete grammar](grammar.md) now gives the stated context bound.

## Width compared with the physical minimum

Every physical state in a return from U is at least (9U-10)/4;
this is the landing value for R and V, and a direct lower bound for
every state of P,Q,D. Thus

    m>=3b/4+1/8>=3z/2+49/8.                          (3)

All retained vertices are at least b/3+7/6. All folded vertices are
greater than (3T-1)/4=2z/3+7/12. Both classes exceed the latter
bound, and every final vertex is at most T. Their width satisfies

    Delta'<2z/9+19/36<4m/27.                         (4)

Also n distinct integers have width at least n-1, so m>27(n-1)/4.
No minimum or width statement is asserted for omitted return words.

## Verification record and controls

This is an author proof. The evidence reconstructs six ordinary two-return
paths, one for each predecessor P or B and each high type Q,D,R, and checks
the complete candidate universes at every maximum for H=8,...,14. These
supersets test the inequalities; the preceding argument supplies the
unbounded quantifiers. Rational closed controls have the same real rank
rotation but nonintegral vertices. They do not supply ordinary spacing.

The positive-forcing defect used for the slope changes sign for 3x-1;
the multiplier five changes the affine rows and period totals. The positive
cycles of those maps are retained in the evidence. H19 nesting and the
normalized alias path remain allowed outside this restricted alphabet.
Nothing here removes arbitrary finite post-cut continuations or proves
that the folded short class has no positive ordinary cycle.
