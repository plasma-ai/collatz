---
name: theory/models_computation/source_elimination/L5497_paired_guard_returns/_proof
desc: "Native paired returns, exact successor modes, original exponent lifts and two unbounded early merger languages."
tags: []
sources: []
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T11:10:00Z
---

# theory/models_computation/source_elimination/L5497_paired_guard_returns/_proof

***

Author-recorded proof of [[theory/models_computation/source_elimination/L5497_paired_guard_returns/_index|L5497]].
E denotes an actual even step x/2 and O an actual odd step (3x+1)/2.
Every triple below lists the source first. Companion positions are
labels of actual forward orbits, not new original integers.

## Entry with one integer parameter

Retain the L5493 original n,R,B,A and its unchanged atom 4/R^2. Write
Y=3^A. On the L5496 fractional exit take q>=3 and

    Z=(27Y+199)/512,
    z=1/5+(3/8)^q*(Z-1/5),
    v2(5Z-1)=3q+2,       U=(3z+1)/4,
    D=(3U-1)/2=(9z-1)/8.

The integer D is positive and D=1 mod9. More precisely the actual
entry retains the equation and valuation

    3^(q+2)*(135Y+483)=2^(3q+11)*(10D-1),
    v3(10D-1)=q+3.

The valuation follows because v3(135Y+483)=1. Both original companions
m_A and m_(A+4) have rank strictly below R. From S=Y-7 and the
post-first-O companion values Y-1,81Y-1, respectively, the words are

    source:  W (OEE)^q OEO,
    old:     V (EEO)^q EEE,
    changed: P_q OEEOO,

where W=EEOEEOEEO, V=EOEEOOEOO and
P_q=EOEEEEEEOOEEEEEO (OEE)^(q-3). They reach

    G(D)=(D+1, D, 27D-1).

All three normalized clocks are 3q+12. Their original clocks are
B+67+3q from n and 13+3q from each companion. Indeed, at z the
two companion values are 9z-1=8D and 36z-7=32D-3; the stated
suffixes give D and 27D-1. The source gives D+1. These letters are
native for every integer D in this entry, independently of v2(D).

This is the uncompressed entry to L5496's three-value successor. If
D=2^(r-1)C with C odd, advancing r-1 further common steps gives
its three values. No original label, mass or ternary condition is
replaced by the parameter C. Recursive G states below may have
D=4 or7 mod9, so the entry condition D=1 mod9 is not imposed again.

## Four returns with strict integer progress

Each row gives three native words from G(D), the exact guard, and the
new parameter. The endpoint is G(D') with the same ordered companions.

| Guard | Source | Old | Changed | D' |
| --- | --- | --- | --- | --- |
| D=179 mod256 | EEOEEOEO | OOEEOEEE | EEEEEOOO | (27D+31)/256 |
| D=883 mod1024 | EEOEEOOEEO | OOEEOEOEEE | EEEEEOEOOO | (81D+157)/1024 |
| D=11 mod1024 | EEOOEEEOEO | OOEOEEOEEE | EEEOEEEOOO | (81D+133)/1024 |
| D=15411 mod32768 | EEOEEOEEE OOOOEE | OOEEOEEOO EEOEEE | EEEEEOOEO EEEOOO | (729D+4805)/32768 |

Composition of the native affine letters proves each row. Each word
has length equal to the number of guard bits. Checking the letters on
the stated residue proves them for the entire cylinder: adding a
multiple of 2^t to D changes every prefix of length at most t by an
integer divisible by its required remaining power of two. All values
are positive on positive D. In each row b<2^t-a for D'=(aD+b)/2^t,
so 0<D'<D for every positive D satisfying its guard.

The first return can be repeated maximally. Its guard is exactly
v2(229D-31)>=8 and

    229D'-31 = (27/256)*(229D-31).

Thus the maximal number of consecutive first-row returns is
floor(v2(229D-31)/8). It is finite for each positive integer D, which
cannot equal 31/229. The decrease ranks these actual returns, not
unresolved excursions elsewhere in the guard forest.

At D=883 the second row sends G(883) to G(70). Thus D=1 mod9 is
not a recursive invariant. This binary guard has actual original
lifts; the small local D=883 is an algebra calibration, not a giant
original. The exact ternary successor valuations in the four rows are
respectively

    3+v3(5D+1),       1,       2,       3.

They follow by substituting each D' in 10D'-1. In particular the
original condition v3(10D-1)=q+3 must not be imposed again after a
return. Its original q and equation remain part of the stored history.
There is a weaker universal necessary condition for an ordered affine
G return. If its common length is t and its common odd count is o,
write its three word maps as (3^o*x+c_i)/2^t. Equal source/companion
slopes force the same o. It is nonzero for a nonempty return, and each
c_i is nonzero mod3: the term from the last O is a power of two, and
every preceding term is divisible by3. The source/old identity gives

    c_source-c_old=2^t-3^o.

Two nonzero residues mod3 with this difference force c_old=2^t mod3.
Consequently D'=(3^o D+c_old)/2^t is 1 mod3. This condition concerns
the actual new parameter; it does not erase the original ternary guard.

## A complete intermediate transition, with its open successors

The following states are useful with their ordered companion labels:

    J(x)=(x,9x-1,9x-2),       K(x)=(x,9x-1,27x-5),
    Q(u)=(u,3u-2,9u-7).

For example G(D) on D=19 mod32 follows source EEOEE, old OOEEO,
changed EEEEE to J(x), x=(3D+7)/32. Here x can have either parity;
the following complete transition is explicitly for odd x.

Set v=v2(5x-1), which is finite on positive x. If v>=4, source OEE
and old EEO give x'=(3x+1)/8 odd. The changed word is OOE from J
and EOE from K, and the result is K(x'). This reduces v by3.
The maximal block therefore ends at v=1,2 or3. The entire exit is:

| v | Source word | Old word | Changed from J / K | Endpoint |
| --- | --- | --- | --- | --- |
| 1 | O | E | O / E | Q(u), u=(3x+1)/2 odd |
| 2 | OEO | EEE | OOO / EOO | G(D), D=(9x-1)/8 |
| 3 | O E^g | EE O^(g-1) | O w_g / E w_g | F_g(u), u=(3x+1)/2^(g+1) odd |

In the last row g=v2(3x+1)-1>=3, and w_g is the length-g prefix of
(OEO) repeated. Put g=3h+s, 0<=s<3. The exact endpoint is

    F_g(u)=(u, 3^g*u-1, 3^(2h+2+[s>0])*u+c_s),
    (c_0,c_1,c_2)=(-7,-10,-5).

To verify the unbounded row, after its first changed-companion letter
the value is 9*2^g*u-7. For the next g letters the positive variable
term is even until the last division, so native parities follow the
cycle -7,-10,-5,-7. That prefix has 2h+[s>0] odd letters. This gives
the displayed coefficient and constant. The old companion's two E
letters followed by g-1 O letters give 3^g*u-1. The source formula
and the other rows follow directly by substitution. In particular the
negative cycle is only a device for deriving a native finite word;
no negative or adic source replaces the positive original.

This compresses all g, but does not close the odd-source F_g guards.
If u is even, there is a universal further fold

    F_g(u) -> F_(g+1)(u/2).

The source letter is E, the old letter O, and the changed letter is
the native letter at c_s. The three constants rotate in the same
cycle, proving the formula for every g>=3. It strictly decreases u,
even though it increases g. For fixed u its entire even run is finite.

There is also an unbounded return inside F_3. On u=35 mod64, the
three words OOEEEE, EEEEOO, EEOOEE give F_3(u'), where

    u'=(9u+5)/64 < u,
    11u'-1=(9/64)*(11u-1).

The maximal repeat count is floor(v2(11u-1)/6); its endpoint may be
even and must then use the even fold or retain that guard. On u=147
mod256, source OOEEOOEE and old EEEEEEEO meet at
(81u+125)/256. On u=147 mod512 this meeting is odd. The changed
word EEOOOOOE reaches (19683u-857)/256 and remains separately
labeled. These formulas are native by the same residue check.

The fourth G return passes through F_3 and illustrates why a single
local height change is not a global obstruction. G on D=51 mod512
reaches F_3(u), u=(9D+53)/512, by the three nine-letter prefixes
EEOEEOEEE, OOEEOEEOO, EEEEEOOEO. If u=15 mod64, source OOOOEE,
old EEOEEE and changed EEEOOO give G((81u+1)/64). That local
source step expands with slope81/64, but the composite G parameter
map is (729D+4805)/32768 and strictly decreases D.

The Q mode also has a complete immediate transition. For u=1 the
source is the absorber. Otherwise its rows are:

| Guard | Source / old / changed words | Endpoint |
| --- | --- | --- |
| u=1 mod4 | OE / OE / EO | Q((3u+1)/4) |
| u=2 mod4 | EO / EE / OO | G((3u-2)/4) |
| u=0 mod4 | EE / EO / OE | K(u/4) |
| u=3 mod4 | OO / OO / EE | (D+3,3D+2,D), D=(9u-7)/4 |

The first row strictly decreases u>1 and reduces v2(u-1) by2;
its maximal repeat count is floor(v2(u-1)/2). In the last row the
gap-three form H(D)=(D+3,D,3D+2) is obtained only by swapping
the two companion positions, carrying their original labels with them.
It is not a new companion choice.

H is not declared closed. A native repair on D=477 mod2048 uses
EEEEE OOOOEE, OEEOOEEOEEE, OEOOEEOEEOO and reaches
G((81D+275)/2048), a strict parameter decrease. Thus that successor
has actual returning guards. The complementary H guards remain open.

## Two unbounded languages on actual originals

The first family follows the original G entry, repeats its first
eight-letter return k>=0 times, and imposes D_k=12 mod16. It then
uses source OEE, old EEO, which meet at (3D_k+4)/8, an odd integer.
The changed word OOE is retained at the same clock. Its full suffix
length from S is

    L=3q+8k+15,
    original source clock B+70+3q+8k,
    original companion clock 16+3q+8k.

The second family follows the original G entry, takes the nine-letter
G-to-F_3 prefixes above, repeats the six-letter F_3 return k>=0 times,
and imposes u_k=147 mod512. Its eight-letter terminal just proved
has

    L=3q+6k+29,
    original source clock B+84+3q+6k,
    original companion clock 30+3q+6k.

Both languages merge with the old original m_A; the changed companion
is carried throughout and makes the paired recurrence explicit. No
merger is inferred merely from the ordering of the three values.

For every fixed q>=3,k>=0, invert the source affine word before its
terminal: its coefficient is an odd integer over a power of two.
Prescribing source13 mod16 in the first family, or147 mod512 in the
second, gives a unique Y class modulo 2^(L+1). Direct substitution
recovers Y=11 mod16, A=187 mod256 and the actual maximal valuation
v2(5Z-1)=3q+2. Uniformly in q this also follows from the displayed
entry equation: 10D-1 is odd, so v2(135Y+483)=3q+11. The
eight-letter repeats have exact valuation8k at
entry, and the six-letter repeats have valuation6k+4. All prefixes
are therefore native, including the stated maximal return counts.

The elementary power-of-three lift gives an A class modulo 2^(L-1)
in A=3 mod4. The actual original progression

    A=3431988929960215+12353467925678940*j

has step of exact two-adic valuation2, so there are infinitely many
nonnegative j in that class. This is an original-source existence
argument for each finite certificate, not a fixed-source extinction
argument from varying lifts. For example q=3,k=0 in the first family
has Y=21227835 mod2^25, A=2598843 mod8388608 and
j=863615 mod2097152.

For the early-merger assertion retain B>=72*(L+1). All prefixes after
W have a positive affine constant in (3^o Y+c)/2^t. Before that,
the nonzero odd-checkpoint constants are exactly those covered by
L5496. Its proof gives rho(prefix)>=Y/6^(L+1)>R, using the stated
height guard. Each terminal here is odd, so every even prefix shares
rank with a later odd prefix inside the word. L5493 covers the earlier
part through S. Thus these mergers precede every original rank payment.
There are finitely many smaller B per parameter pair; they remain
outside this early assertion, not silently absorbed. The literal words
and returns themselves do not require the extra height guard.

## Two proposed global shortcuts fail or remain unproved

The mod-nine invariant already fails at G(883)->G(70). Simultaneous
domination by the two companions also fails. At the aligned U checkpoint
before G, the triple is (U,3U-1,27U-10). On U=-1 mod1024 its
nine-letter words O^9, EE O^7, OOEOOOEEE have endpoints

    source:  (19683U+19171)/512,
    old:     (6561U+6049)/512,
    changed: (6561U-2143)/512.

The source exceeds both for every positive U. The compatible local
example U=66559 has U=1 mod3. Each fixed q>=3 has actual original
lifts, including arbitrarily large ones satisfying the early-rank height
guard for this finite prefix. This refutes a pointwise envelope rule,
not a later merger or a protected-checkpoint selector.

The stronger conjecture that every ordered affine G return decreases
D is unproved here. Its slope obstruction has an exact finite-word
test. Let C_(t,o) be
the set of constants of length-t words with o odd letters. For an
expansive ordered return, a=3^o>2^t, delta=a-2^t, and there must be

    c in C_(t,o),   c-delta in C_(t,o),   27c+delta in C_(t,o).

Conversely such words supply the affine return on the common native
cylinder of the rational fixed parameter -c/delta; positive integers
in that cylinder satisfy the same finite words. To see native
compatibility, any word's fixed point c/(2^t-a) lies in its unique
parity cylinder, and the other two fixed points here are respectively
one larger and 27 times the parameter minus one. This criterion uses
the same ordered companions; an interchange requires a separate test.
For this exact test the minimum word constant is3^o-2^o and the maximum
is2^(t-o)*(3^o-2^o). The triple must therefore have
c>=delta+3^o-2^o and c<=(2^(t-o)*(3^o-2^o)-delta)/27;
empty intervals eliminate a slice without enumeration. The evidence
tests t<=24 exactly and finds no expansive ordered return.
This finite absence is not a universal contraction theorem. Even after
excluding slopes above one, a return D'=(aD+c)/(2^t) with a<2^t
strictly decreases only for D>c/(2^t-a). Its finitely many smaller
positive parameters on the native guard must be checked or retained;
they are not discarded by the slope test. The four displayed returns
already have their stronger all-positive-parameter decrease proved.
There is also a uniform original-threshold check for these exceptions.
Every length-t word has constant c<=3^t-2^t, since taking O at each
letter maximizes the nonnegative constant. Thus c/(2^t-a)<3^t for
a<2^t. At an unpaid G(D), rho(D+1)<=D+2 and rho(D+1)>=R.
If R>3^t+2, therefore, D>=R-2>3^t>c/(2^t-a), forcing D'<D.
Equivalently every such return of this length either starts after rank
payment or strictly decreases D. Returns outside this length/threshold
condition keep the finite exceptions; the statement does not bound
how long the next return takes.
Neither a universal slope theorem nor checking those finite exceptions
would supply complete return coverage.

All unresolved guards retain their original atom 4/R^2, both actual
companion clocks and the unchanged threshold R. Returns advance those
clocks; no reset to zero is permitted. Reassignment is not absorption,
and only literal absorption supplies signed terminal flux. The native
3x-1 cycles through5 and17 and5x+1 cycles through13 and17 retain
their positive mass. At the original n=3 mod4 packet entry their first
images are even, so they fail the required plus-three OO guard.
