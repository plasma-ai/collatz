---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_word_edits
title: "Native word edits and incoming price"
desc: "Global odd ordinals, coupled cancellation and the known half-price identity retain their native guards while a late application can remain unpaid against its original."
tags: []
sources: []
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:23:09Z
---

# Native word edits and incoming price

***

The overlapping half-price identity below is the forward form of
[[theory/models_computation/source_elimination/L12273_coordinated_transfer_and_three_even_tails/_index|L12273's native half-endpoint theorem]].
Its forward word-edit derivation and original-price application are
retained here as supporting mathematics, not a second claim of the same
identity. The broader universal balanced-edit proposal is refuted by
[[theory/models_computation/source_elimination/L12714_balanced_word_edit_obstruction/_index|the terminal-charge obstruction at 27]].

## Full-price rightward edits

For a forward native word of length l and b odd letters, write its shifted
constant as m. At a fixed positive endpoint x its initial shifted value is

    Q=(2^l(x+1)-m)/3^b.

The donor is canonical when Q is even and 3-free. All comparisons below retain
the original R; producing a smaller intermediate donor than another unpaid
donor does not by itself give Q<R.

Suppose the c-th O of the full word is at global index j, and is followed by
at least r E letters before the next O or word end. Move this O right across
r of those E letters. The shifted constant increases by

    2^j(2^r-1)*3^(b-c),

so the edited starting value is

    Q'=Q-2^j(2^r-1)/3^c.                              (1)

The ordinal c is global, including the initial maximal odd run. It cannot be
replaced with the count in a chosen suffix. For an originally integral Q,
the exact native domain of this edit is

    3^c | 2^r-1,

equivalently r is a positive multiple of 2*3^(c-1). This explains the
exponential reserve demanded by a single isolated move.

Final integrality suffices for the edited formal word to be native. A first
wrong binary division introduces an odd numerator over a power of two; later
odd multiplication, integer addition, and halving cannot remove that
denominator. The final integral endpoint is therefore impossible after a
wrong division. Starting from an integral nonpositive ordinary input also
cannot reach a positive endpoint under native 3x+1 steps. Hence Q'>=2 follows
automatically from integrality and the fixed positive endpoint.

An integral edited start need not already be canonical. Two valid ways to
obtain a canonical donor must retain their different clocks:

* If v=v3(Q')>=1, then P=(2/3)^v Q' is even and 3-free. Its initial O^v
  reaches Q'-1, so its clock to x is l+v. This also works when Q' is odd.
* If Q'-1 is even and the edited word contains an O, strip its initial
  E^a run to the first odd state z. This run ends before the displayed
  edited path ends. Normalize z+1 by its full 3 valuation v. The resulting
  canonical head P=(2/3)^v(z+1) reaches x in l-a+v steps.

Both constructions give P<=Q'. If both apply, they need not give the same
head or price. When Q' is already canonical, use P=Q'. Thus (1), when
integral, supplies P<Q and a literal common future. If Q=R is the actual
original head, this is a direct C-consumer certificate.

## A paired cancellation and its first test

Let consecutive global O ordinals c,c+1 occur at j,j+L, in the pattern

    O E^(L-1) O E^6,             L>=3.

Replace this pattern by

    E^2 O E^(L+3) O.

The first O moves right by two and the second by six; the total length and
odd count are preserved. The total price decrease is

    Delta Q=2^j(1+7*2^L)/3^(c-1).                     (2)

Consequently the exact native domain is

    v3(1+7*2^L)>=c-1.

For L=11, the identity 1+7*2^11=3^5*59 permits c<=6. A fully native
test at c=6, j=5 is

    R=16013888,     Q'=16012000,     x=4175,
    source word: OOOOOOEEEEEEEEEEOEEEEEE,
    donor word:  OOOOOEEOEEEEEEEEEEEEEEO.

Both words have length23 and seven O letters. Their shifted constants are
8453952 and12583008. Their difference is 3^7*1888, so the price decreases
by1888. Both heads are canonical. Exact integer execution checked every
branch and the common endpoint. This is a conditional native operation;
the ternary guard in (2) is not a coverage theorem.

## Overlap removes the exponential local reserve

There is a stronger hierarchy that genuinely overlaps the edits. For every
h>=1 the following two formal words have equal endpoints:

    O^h EE acting on n,
    E O^(h-1) E O acting on n-1.                       (3)

For a source beginning with its maximal O^h run, the native condition is
exactly the two subsequent E letters. To see the full-price cancellation,
move the first h-1 O letters right by one place and the final O right by
two. Their global ordinals are 1,...,h. Formula (1) gives the total
decrease in the initial ordinary input as

    sum_(c=1)^(h-1) 2^(c-1)/3^c + 3*2^(h-1)/3^h
    =1-(2/3)^(h-1)+(2/3)^(h-1)=1.

The shifted O positions do not collide: they are 1,...,h-1,h+1. Only
two E letters are needed, for arbitrarily large global h. The earlier
exponential reserve was therefore an obstruction to an isolated move,
not to this overlapping hierarchy.

Here is the complete native and price statement. Let

    R=2^h u,       h>=2,       u odd and 3-free,
    3^h u = 1 modulo4.                                (4)

The actual source R-1 has the literal word O^h EE and endpoint

    x=(3^h u-1)/4.

The canonical donor Q=R/2 has the literal word

    O^(h-1) E O,

and the same endpoint. Indeed its state after O^(h-1) is
3^(h-1)u-1, which is2 modulo4 by (4). The following E produces an odd
integer, and the last O gives (3^h u-1)/4. Thus

    Q<R,
    T^(h+2)(R-1)=T^(h+1)(Q-1)=x.                     (5)

Any common continuation may be appended without changing this price.
No asymptotic estimate, density statement, or changing original is used.

For h=1, the same identity is OEE versus EEO. The native guard is
u=3 modulo4. The edited ordinary input is2u-2, with exactly two
initial E letters. Put z=(u-1)/2 and v=v3(z+1). The canonical donor

    P=(2/3)^v (u+1)/2 < R

has clock v+1 to the source's clock3 endpoint. These are the exact
small-h branch and its clocks, rather than an implicit normalization.

The test R=64, h=6, u=1 is useful because the source does not undergo
ordinary size descent before this meeting:

    63 ->95 ->143 ->215 ->323 ->485 ->728 ->364 ->182,
    31 ->47 ->71 ->107 ->161 ->242 ->121 ->182.

The source clock is8 and the Q=32 donor clock is7. Even the one-O
canonical predecessor of endpoint182 has head122>64. Thus the
overlapping donor is more than that endpoint normalization or ordinary
first descent. A second valid normalization of the edited input gives
Q=28: its word O^2 E O^5 E O reaches182 in10 steps. One must keep
the selected normalization and its actual clock.

## Why the same overlap does not pay the fixed huge original

The complete known source entrance begins (OOE)^10 E. Write R for its
unchanged original canonical head. After j OOE blocks the shifted state is

    S_j=(9/8)^j(R+4)-4.

At j=9, the following OOEE is native, so (5) gives the local canonical
donor Q_1=S_9/2. But its price relative to the original R is

    Q_1-R
      =[(9^9-2*8^9)R+4(9^9-8^9)]/(2*8^9)>0,

because 9^9-2*8^9=118985033>0. This is unpaid for every positive R
in that entrance, independently of how large its exponent is.

A further legitimate simplification of this particular h=2 donor gives
the one-O predecessor of the common endpoint:

    x=(9S_9-4)/16,
    Q_2=(3S_9+4)/8,
    T(Q_2-1)=x.

It is canonical on the native OOEE guard, and Q_2<Q_1 when S_9>4.
Nevertheless its exact original-price difference is still positive:

    Q_2-R
      =[(3*9^9-8^10)R+12*9^9-8^10]/8^10
      =[88519643 R+3575304044]/1073741824 > 0.          (6)

Thus neither local reduction pays the unchanged huge source. This
failure is an accumulated-height cost, not failure of the native overlap
identity. It excludes this application at this cut; it does not exclude
later native operations or other donor words.

If an O^hEE block is instead internal after a source prefix of length j
and a O letters, its raw unit decrement pulls back to2^j/3^a at the
original input. For a>0 this is not integral. The local identity therefore
cannot simply be transported through an unchanged earlier prefix and
called a new canonical donor. Formula (6) is a separate check of the
valid local donor, charged to the actual original.
## Controls and integrality

For the general odd map (m*n+c)/2, the two words in (3) require a
decrement of the ordinary input equal to

    c*[sum_(r=1)^(h-1) 2^(r-1)/m^r
        +3*2^(h-1)/m^h].

For3x+1 this is1. For3x-1 it is-1, so the raw edit raises n to n+1.
That sign alone does not establish failure of a final-price reduction:
stripping the edited initial E can still produce a cheaper ordinary
donor. The exact native paths

    41 ->61 ->91 ->136 ->68 ->34,      OOOEE,
    42 ->21 ->31 ->46 ->23 ->34,       EOOEO,
    21 ->31 ->46 ->23 ->34,            OOEO

show a valid merger from the cheaper donor21 against source41.

The scoped control check is at the minima of the stated cycles. The
minimum5 has path5 ->7 ->10 ->5, with initial maximal O run2 followed
by just one E. The minimum17 has the cycle

    17 ->25 ->37 ->55 ->82 ->41 ->61 ->91 ->136 ->68 ->34 ->17.

Its initial maximal O run4 is also followed by just one E. Thus the
two-E native guard fails at both cycle minima. The local merger at41
pays against41 but its donor21 remains above the cycle minimum17;
it supplies no descent below that unchanged original minimum. This is
the control's precise native-domain and original-price failure, not a
claim that the local identity cannot reduce any control-map source.

For5x+1 the raw decrement is

    1/3+(4/15)*(2/5)^(h-1),

strictly between1/3 and1 for every h>=1, hence never an integer.
The proposed native edited start then fails integrality. These scoped
checks show why (3) supplies no descent certificate at the specified
control-cycle minima.

The native domain uses one positive ordinary R, its finite maximal odd
run h, and its actual next two letters. The full price and both literal
clocks are explicit. No 2-adic survivor or changing finite realizer
supplies these conditions for one fixed ordinary original.
