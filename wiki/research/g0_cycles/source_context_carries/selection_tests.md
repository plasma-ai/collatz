---
name: research/g0_cycles/source_context_carries/selection_tests
desc: "Exact pair, depth, count-charge, smallness and base-exit tests with their scoped repairs."
tags: []
sources: []
created: 2026-10-29T20:48:16Z
updated: 2026-10-29T20:48:16Z
---

# research/g0_cycles/source_context_carries/selection_tests

The following attempts act on GAP19-U. Each native example is a complete
positive integer 3x+c cycle at its stated c, not an ordinary countercycle.
The exact source constructor takes c=D/gcd(D,rho), x_0=rho/gcd(D,rho)
and reconstructs all rows and the seam. All source exponents and every
tested excursion are exact; displayed decimal ratios are only summaries.

## 1 Raw phase differences do not transport as literal rows

For two source phases put delta=x_i-x_j. If their next exponents agree
at a, then delta_next=3delta/2^a. Their stripped 2,3-free parts agree.
If e_i=a<e_j=b, exact subtraction instead gives

```text
delta_next=3delta/2^a+(2^(b-a)-1)x_(j+1),
v2(delta)=a.                                           (9)
```

The extra term depends on an actual source value. Deleting it, or
declaring (9) the ordinary map of the stripped difference, is invalid.
This is the exact break in a putative pair-contraction argument.

The full first test on the source 1^7 2^10, c=71515, G=71,
R=(10,10), follows all 70 distinct stripped seeds from its 136 pairs
to a certified exit or repeated state. Of these, 59 reach below c,
9 enter smaller-rank cycles, and 2 enter cycles of equal or larger
rank. Thus every pair being useful is false even on this complete
source, while useful selection remains possible there. In particular
the (3,14) seed enters rank (40,28), whereas (2,12) enters rank (10,6).
An orbit cutoff is treated as unresolved, never a successful exit.

The repair is to follow actual excursions, with their full affine terms,
and choose among phases. On the retained large raw-pair input, begin
with the 15601-letter word in the retained phase-local-interval input
`wiki/research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/assets/mod12_word.json` and interchange letters 15517
and 15576. Its totals are K=15601,A=24727 and G=1. The pair
(15569,15583) has v2=19,v3=0 and stripped input in

```text
35.84966651 c < Y_0 < 35.84966652 c.
```

Its actual eleven-row exponent word is (1,3,1,2,2,1,3,1,3,2,4), with

```text
2^23 Y_11=3^11 Y_0+1860191c,
0.97880981 c < Y_11 < 0.97880982 c.
```

The embedded segment Y_5 -> Y_8 has word (1,3,1). With
eta=Y_8-Y_5, it satisfies 5Y_5=31c-32eta and
-1.85c<eta<-1.84c. This is a jointly paid near-return and exit on one
source. raw35_replay.py rechecks its complete source, pair and all eleven
rows. It does not rerun or assert a global all-pair minimum census.

**Post-mortem.** Pair transport pays exact arithmetic but supplies no
uniform literal clock. Actual excursions repair these controls, including
the large seed above 35c, yet the two bad seed basins show why a selector
is essential. This motivates using relations rather than one prescribed
pair, without assuming that relations themselves are literal trajectories.

## 2 A fixed-depth nonzero carry can fail for a very long time

The retained 1224-letter test source has
the alternating cuts (3,309,615,921). Its normalized quotient carries
can stay zero for 122 macro rows. Reconstructing its raw source here,
the same alternating relation has no nonzero raw carry until parent
depth 294. Its first stripped carry is less than 10^(-148)c. All the
count-band conditions in L12549 hold for this relation: each sign
class has only two elements.

All-depth refinement repairs this obstruction to nonvanishing, but no
fixed universal depth can replace it. Here is a complete family showing
the scope, including a large-minimum guard. Let the four terminal words be

```text
B0=1122122221, B1=1121222221,
B2=1211222221, B3=1212122221.
```

They share cell (10,16), with rho(B0)+rho(B2)=rho(B1)+rho(B3).
Prepending a common run of L twos to each and concatenating the four
blocks gives a primitive native cycle with the alternating boundary
relation. Its first nonzero carry has parent depth L+1. Exact first
tests ran for L=0,1,2,6,20,100. The nonbinary common prefix (3,1)
also gives a complete 48-letter source, with first nonzero parent
depth 3 and stripped carry less than 6*10^(-8)c.

For a high-minimum version take the retained primitive Q of cell
(306,485), whose complete native cycle has minimum greater than 4000c.
It starts with 22, ends with 11, and its longest cyclic one-run is 5.
Let M=1^8 2^12 and concatenate the four blocks Q^L M B_i.
Their common length and exponent sum are n=306L+30 and a=485L+48.
The alternating boundary relation persists because their slopes agree
and their alternating affine contents sum to zero.

Put r_Q=3^306/2^485 and r_V=3^30/2^48. We have 1/2<r_V<1,
and every prefix gain of M B_i is greater than 1/4. Let y_Q be Q's fixed start and r_L=r_Q^L. At a minimum block boundary y, positivity of each terminal affine term gives

```text
y > r_V*r_L*y + r_V*(1-r_L)*y_Q.
```

For any L with r_L<=1/2, this implies y>y_Q/4. Thus every block start is greater than one quarter of Q's fixed start. Iterating Q is a convex interpolation toward its fixed point;
each phase in a Q-copy is therefore above one quarter of the
corresponding Q phase. Every final M B_i phase is above one sixteenth
of Q's minimum. Thus the whole source has minimum greater than 250c.
It also satisfies A/K<8/5.

The four marker one-runs have length 10, incorporating Q's final 11,
and are the only runs of that length. Their equally spaced positions
force any period to be a multiple of n; the four distinct B_i exclude
period n or 2n. The full word is primitive. Its chosen boundary relation
first separates at parent depth 306L+21, which is unbounded.

guarded_delay.py checks Q, the prefix inequalities and a compressed exact
source at the first L with r_Q^L<=1/2, namely L=679. Its totals are
K=831216,A=1317452, and the first nonzero depth is 207795. Full
block integrality, source seam, alternating relation and first differing
row are checked with integers; the general native construction supplies
the intervening rows. The offset has 988089 binary digits.

This family deliberately has a limited conclusion. The four boundary
states have range less than c: the terminal content range yields the
bound 2*(177485-160961)/65536<1 after their common prefix. They are
distinct integers, so c>1. Hence the family already has a raw subunit
pair and does NOT retain the earlier all-pair nonseparation guard. It
refutes a bounded horizon for every supplied relation, not adaptive
choice of a relation or pair on each source.

**Post-mortem.** Fixed depth is the wrong resource. The all-depth count
code is the tested repair: it costs at most K/12 bits and guarantees a
nonzero carry by depth K-1. A carry becoming nonzero is still not the
useful-size or literal-return conclusion.

## 3 The first nonzero carry need not be small

Consider the complete native source with four blocks

```text
2222112211 2221222111 2222111221 2221122121.
```

Its K=40,A=64, c=50480223258439,G=124585,R=(24,24).
Its minimum is 795087143808265, between 15c and 16c; it does not
meet a minimum-33c guard. At cuts (0,10,20,30) take signs (+,-,+,-).
The complete proposed code agrees on the two sign subsets. At the
first nonzero split, after common context 222, the exact values are

```text
W1=-3645999686098804, N1=-2,
W2= 1822999843049402, N2= 2,
h1=-1822999843049402.
```

The stripped carry is d=911499921524701 with

```text
d/c=117133/6487>18.
```

This refutes immediate smallness for every code-compatible relation on
native sources. Retaining the child count charges is part of the check.

The literal-excursion repair succeeds on this same d. The exact exponent
word is

```text
(1,2,1,3,2,1,2,2,2,1,1,1,1,1,3,2,1,4,7),
```

and its first subunit state, after 19 rows, is 6061984571963<c.
This repair is fully replayed in finite_replay.py, not inferred from an
averaged contraction.

A wider first test enumerates all disjoint equal-content-sum pairs of
binary (10,16) blocks with balanced first-letter counts, concatenated
in the canonical ordering implemented by raw_refinement.py, excluding
nonprimitive concatenations. It has 12627 presentations. At the first
nonzero split, 12488 have balanced child counts and 139 have nonzero
child charges. The greatest stripped-carry ratio in the balanced class
is 1581773885/7781751697<1; in the charged class it is
214813/6487>33. This is a complete finite catalog in that construction,
not a classification of all relations or all block orderings.

The full actual-orbit replay of its 5323 distinct normalized carry
inputs resolves all presentations: 12616 reach below c, and 11 enter
strictly smaller-rank cycles. No base, equal/higher or unresolved orbit
appears in this catalog. The larger (12,20) block test has 86152
presentations and maximum first-carry ratio 3574789/517135>6.
Its selected bad example, ratio 1512949/517135, reaches below c after
23 rows. Only that selected repair, not every orbit in the larger
catalog, was followed to resolution.

**Post-mortem.** Dropping count charges or demanding immediate smallness
would lose valid source relations. Actual trajectories repair every
tested carry in the smaller construction, but the catalog cannot imply
the ordinary selector. The favorable balanced-count subcase remains a
possible source of an estimate, not a proved universal inequality.

## 4 An ordinary base exit survives the local repairs

The actual ordinary orbit of 1789722051 reaches 1 in 94 odd rows.
At phases (59,43,41,20) its values are (19547,15227,6767,11087).
With alternating signs they have sum and count zero, and all next
exponents are one. After that common row the first differing split has

```text
W1=-9720, W2=4860, N1=N2=0,
h1=-4860=-2^2*3^5*5.
```

The stripped carry is 5 and its actual next state is S_1(5)=1.
Every deeper count-band condition is automatic for two elements of
each sign. This is an ordinary, exact, local counterexample to the
claim that these conditions alone exclude a base exit. It is an open
source path, not a counterexample under cyclic closure and leastness.

Following this selected input for longer cannot repair its landing at 1.
The repair must change the chosen relation, use global ordinary closure,
or give a separate contradiction from the base-landing equations.
No such uniform argument has been supplied. This is the sharp current
failure point of GAP19-U, alongside possible large-rank or unbounded
trajectories on unexamined sources.

## Controls and integrality

The finite code uses an actual finite list of integer phase values;
the count-payment proof uses integer common-context congruences; the
rank consumer uses a single positive ordinary cycle and a literal
integer target. A rational cycle does not supply the same integer sum
range at c=1. Clearing its denominator changes c and changes the scale
of every subunit test. No independent prime-power or local source
conditions replace the full cyclic equations.

The identities alone correctly retain the controls. On the 3x-1 cycle
through 17 with word (1,1,1,2,1,1,4), the relation
17+61=37+41 has first-carry stripped values 1,17,17. Thus they may be
base or on the original cycle. The positive ordinary height argument
uses Lambda>0 and the positive forcing; it does not apply with c=-1.
Negating these controls gives the known negative 3x+1 cycles, excluded
by positivity, not by a false formal identity. The 5x+1 cycles through
13 and 17 are replayed and retained: changing multiplier also changes
the height slope and residue arithmetic. The trivial ordinary cycle
through 1 is never treated as a smaller nontrivial target.
