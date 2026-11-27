---
name: theory/models_computation/source_elimination/L5499_protected_shadow_excursions/_proof
desc: "Exact mixed-return guards and original lifts, with a positive-center proof protecting every selected-companion even run."
tags: []
sources: []
created: 2026-10-27T13:42:00Z
updated: 2026-10-27T13:42:00Z
---

# theory/models_computation/source_elimination/L5499_protected_shadow_excursions/_proof

***

Author-recorded proof of [[theory/models_computation/source_elimination/L5499_protected_shadow_excursions/_index|L5499]].
All words use the native shortcut letters E:x/2 and O:(3x+1)/2.
The original n,R,A,B, atom4/R^2, original ternary equation and
companion labels have the meanings in L5497 and L5498. A parameter at
a checkpoint is never a replacement original source.

## One complete G-entry branch

Write Y=3^A and W=EEOEEOEEO. At the valuation-two entry with q=6,
the source word and the post-first-O word of m_(A-6) are

    W (OEE)^6 OEO,
    EOEOOEEOOEOOOOOOOOEOOEOEEEEOEE.

Both have length30. They send Y-7 and 3^(-6)Y-1 to the same
integer D+1. The first has11 odd letters and the second17, so their
Y coefficients agree. Composition verifies their constants agree.
The second word is native on the whole source entry cylinder: its
length30 guard equals the source guard v2(135Y+483)=29.
One may check it at the rational center

    Yc=(2^29*(-61)/3^8-483)/135,

where D=-6, and then use the binary cylinder principle. The odd
denominator3^6 does not alter binary parity; the actual Y is divisible
by3^6. The retained word and coefficients are checked in the evidence.

The initial integer m_(A-6)=2*3^(A-7)-1 is positive and has
rank2^(A-6)<R. Its first O gives the compared value, so the original
merger clocks are B+85 and31. This settles this whole entry branch
under the original rank induction, independently of later shadows.
On D even the merger is odd, and the L5496 estimate certifies that
it precedes rank payment when B>=72*31, as every original here does.
No early assertion for the complementary parity is needed for coverage.

## Two returns that do not share a decreasing valuation

At S=P+12 define these native macro words:

| Macro | Guard | Source word | Companion word | New P |
| --- | --- | --- | --- | --- |
| C | P=95 mod256 | OOEOEOOE | OOOOOEEE | (243P+211)/256 |
| X | P=2011 mod2048 | OOOEOOOEEEO | OOEOOOEEEOO | (2187P+5143)/2048 |

Each returns to S'=P'+12. C is L5498's contracting return. X
strictly expands every positive P on its guard; for instance P=2011
goes to2150. Its two word constants are3475 and5143, respectively.
The exact transports are

    13 C(P)-211=(243/256)*(13P-211),
    X(P)+37=(2187/2048)*(P+37).

The guards are equivalently divisibility by2^8 and2^11 of the two
left-side centered parameters at entry. The maximal consecutive repeat
counts are floor(v2(13P-211)/8) and floor(v2(P+37)/11). Both are
finite for a positive integer P. In particular P=-37, the common
negative-seventeen cycle center of X, is not an allowed original or
positive parameter. X shadows that center; it is not a positive cycle.

Neither valuation ranks arbitrary mixed excursions. Put

    P=-37+2048w.  Then X(P)=-37+2187w,
    13P-211=4*(6656w-173),
    13X(P)-211=28431w-692.

For any k>=1, choose positive w in the class

    w=(692+2^(8k))*28431^(-1) mod2^(8k+1).

Then one maximal X block raises the C valuation from2 to exactly8k;
v2(P+37)=13, so that X block consists of precisely one return.
Conversely put P=95+256w. Then C(P)=91+243w and

    P+37=4*(33+64w),       C(P)+37=128+243w.

Choosing positive w=(-128+2^(11k))*243^(-1) mod2^(11k+1)
gives one maximal C block followed by exactly k X returns. Its C
valuation at entry is10, and its X valuation rises from2 to11k.
These congruences have arbitrarily large positive lifts. They refute
global decrease of either local valuation, not other progress rules.

For completeness, the exact maximal X exit has only eleven phases.
If v2(P+37)=11j+s, 0<=s<11, first take j X returns, then s
letters of the two X words and the opposite companion letter. The
resulting relation S'=3^a P'+b is the following, in order s=0..10:

    (0,6), (0,9), (-1,40/3), (2,62), (0,10), (0,15),
    (-1,67/3), (1,101), (1,50), (2,26), (0,4).

This follows from the pair recurrence, and retains the actual ternary
guard of each fractional row. It is a complete exit table for this
return block, not a declaration that the eleven resulting types close.

## Arbitrary mixed words have actual original mergers

At S=P+12 the source word EEOEEOEE and companion word EEEOEEEO
merge on P=40 mod256 at (9P+152)/256. The meeting is odd on
P=296 mod512. Thus every finite word tau over C,X, followed by
this terminal, defines a nonempty binary cylinder. Precisely, start
with P=296 mod512 and reverse each macro using its odd affine
numerator: a macro (aP+b)/2^t sends a target class modulo2^d to
the unique entry class

    P=(2^t*target-b)*a^(-1) mod2^(d+t).

The class automatically has the macro's native guard. This use of
the inverse of an odd coefficient is a guard calculation for fixed
forward words, not an inverse-orbit supplier.

For every q>=5,r>=14 the L5498 s=0 exit has

    P=(3^(2r)M-29)/2,       S=P+12,
    D=-6+2^(3r)M,          M positive odd.

Let tau contain c copies of C and x copies of X. The full source
suffix length from Y-7 is

    L=3q+3r+21+8c+11x.

The odd-terminal guard gives a unique odd M class modulo
2^(10+8c+11x). Substitute it in the original equation

    3^(q+2)*(135Y+483)=2^(3q+11)*(10D-1).

It gives a Y class modulo2^(L+1). Its low bits are Y=11 mod16,
and its power-of-three exponent is A=187 mod256. The elementary
power-of-three lift gives A modulo2^(L-1). The original progression
A=3431988929960215+12353467925678940*j has step of exact
two-adic valuation2, hence contains infinitely many such A with j>=0.
The same calculation lifts the mixed valuation-reset examples above.
Their local small integers calibrate the words; they are not themselves
the giant original sources.

The actual original clocks are B+55+L and1+L, using the same
eligible m_(A+2) throughout the mixed words. Under B>=72*(L+1)
the L5496 bound keeps every source rank before and at this odd merger
strictly above R. The finitely many smaller B for each fixed q,r,tau
remain exceptions to the early assertion, not to the literal merger.
The original atom is not removed at a return or companion choice.

## Recover the old companion at all nine exits

The selected companion of L5498 is denoted P; retain the original
old companion m_A as Q. Write the immediate exit as

    S=3^a P+b,       Q=3^k P+N,       N=(f*3^k-1)/2.

All the parameters in this table are exact:

| q range | s | a | b | k | f |
| --- | --- | --- | --- | --- | --- |
| 3 | 0 | 1 | 8 | r-2 | 7 |
| 3 | 1 | 0 | 11 | r-3 | 29 |
| 3 | 2 | 3 | 53 | r-1 | 5 |
| 4 | 0 | -1 | 7/3 | r-4 | 29 |
| 4 | 1 | 1 | 4 | r-2 | 5 |
| 4 | 2 | 2 | 17 | r-2 | 7 |
| >=5 | 0 | 0 | 12 | r-3 | 29 |
| >=5 | 1 | 2 | 19 | r-1 | 5 |
| >=5 | 2 | 3 | 80 | r-1 | 7 |

Indeed after G and3r shadow letters the old companion is
3^(3r-3)*2^s*M-1. Its shadow word is EOEE O^(3r-4), and its
immediate exit word is E, OE or OOE for s=0,1,2. Thus
Q=(3^(3r-3+s)M-1)/2. Substitution in the nine L5498 values of P
gives the table. The common normalized clock is

    t=3q+3r+13+s.

The original source clock is B+55+t; each original companion clock
is1+t. Both labels and the original equation remain attached. The
ternary guard making S=(P+7)/3 integral is essential in its row.

## Complete protection through every selected-companion even run

For any of these actual exits put h=v2(P), P=2^h*w with w odd
positive. For 0<=i<=h let c_i=T^i(b), n_i=T^i(N), and let
u_i,v_i count their native O letters. The c_i are interpreted using
binary parity on the odd-denominator rational7/3 in that one row.
Its first step is4; all the other centers are positive integers.
The exact finite prefixes give

    S_i=3^(a+u_i)*2^(h-i)*w+c_i,
    Q_i=3^(k+v_i)*2^(h-i)*w+n_i,
    P_i=2^(h-i)*w.

Their native letters follow from divisibility of the variable term
by2^(h-i) before each step. Actual S_i,Q_i are positive integers;
the rational center is only an affine calculation. At i=h this is
the complete successor with selected companion w odd.

For every one of the original L5498 ranges, Q_i>=S_i for all
0<=i<=h. Here is a proof requiring no bound on h and no termination
assumption about N. Every n_i is a positive integer. Since an O
step at a positive integer multiplies it by at most2,

    1<=n_i<=N*2^(2v_i-i),
    v_i>=(i-log2(N))/2.

Each source center has the following explicit short path to1. Its
subsequent path alternates1,2. The table gives its first hitting
time t0, odd count o0, and the resulting bound a+u_i<=i/2+C
for every i>=t0.

| q range,s | t0 | o0 | C | Analytic minimum r |
| --- | --- | --- | --- | --- |
| 3,0 | 3 | 0 | 0 | 11 |
| 3,1 | 10 | 4 | -1/2 | 11 |
| 3,2 | 9 | 2 | 1 | 11 |
| 4,0 | 3 | 1 | -1 | 12 |
| 4,1 | 2 | 0 | 1/2 | 12 |
| 4,2 | 9 | 3 | 1 | 12 |
| >=5,0 | 7 | 2 | -1 | 14 |
| >=5,1 | 14 | 6 | 3/2 | 14 |
| >=5,2 | 8 | 1 | 1/2 | 14 |

At each listed minimum the integer or rational inequality
N*2^(2C)<4^k holds. It continues to hold as r increases, because
N_(k+1)=3N_k+1<4N_k. Consequently

    delta_i=k+v_i-a-u_i >= k-C-log2(N)/2 > 0.

This is an integer, so delta_i>=1. At i>=t0 the source's
variable term is a positive integer and c_i is1 or2. Hence

    Q_i-S_i=(3^delta_i-1)*(S_i-c_i)+n_i-c_i >= 1.

The finitely many i<t0 are checked directly at the same minimum k:
3^k-3^(a+u_i)>=max(0,c_i-1). That inequality is monotone in k
and gives Q_i-S_i>=0 for every positive variable term2^(h-i)w.
The exact source-center paths and these finite inequalities are part
of the evidence. No sample in h is used to justify the unbounded h.

For q=4,r=5..11, the retained21 old-center words cover all three
s values. On each prefix the affine coefficient of Q_i-S_i is
nonnegative and its value at variable1 is nonnegative. The words
end with both centers in their1,2 cycles and repeat the same ordered
center pair and relative exponent after two more letters. This proves
the comparison for every subsequent i: the constant difference repeats,
and the nonnegative variable coefficient is multiplied by3. The evidence checks the native
words, every prefix inequality and the two-letter continuation, so
these finite r cases are included, not discarded.

The auxiliary N itself is below the original rank. All rows have
N<2*3^r, while 2^(3r)<=D+6<Y=3^A<2^(2A). The middle
bound follows directly from the G equation: D+6 is affine in Y,
its positive coefficient is3^(q+5)/2^(3q+12), and its constant
is at most7; for q>=3 and the original Y>=27 the sum is below Y.
For A>=39,
which all originals satisfy, 2r+1<4A/3+1<=B. Thus
rho(N)<=N+1<=2*3^r<2^B<R. This may supply a finite center
termination certificate from H(R), but the comparison just proved
uses only positivity of that integer center.

## A successive switch beyond the protected run

There is an actual return to a bounded neighboring state after this
interface. Take q=5,r=14,s=0 and P=2^104*w with w positive odd.
At the complete even-run cut, direct composition gives

    S=3^51*w+2,       Q=3^63*w+1,       J=3^52*w+2=3S-4,

where J is the already eligible original companion m_(A+4). The
normalized clock is174. The word for J is retained with the evidence;
its affine identity and native original guard are both checked. The
old-center input is N=2568631 and its104-step endpoint is1.

Impose the further actual guard Q=0 mod2^36, equivalently
w=-3^(-63) mod2^36. With V=Q/2^36 the next36 native letters are

    source: OEOEEEEOEEEOEEEEEOEEEOOEEOOOEEEEEOEO,
    old Q:  E^36,
    J:      OOOOEEOOOEOEEEEOEOOOOEEEOEOEOEOEOEOE.

They reach exactly

    (S',Q',J')=(V+1,V,6561V+1).

One way to verify the words is to set Q=0 formally: the source and
J centers are2-3^(-12) and2-3^(-11). The displayed words send
both to1, with12 and19 odd letters. Their coefficients then give
the stated affine identities. Actual positivity and integrality come
from the positive original, not those formal centers.

The first-even-run guard and this second guard give a single original
Y class modulo2^210, retained with its actual A and j lifts. Hence
there are infinitely many positive originals on it. The original
clocks are B+265 and211 for each compared companion. In particular
the old Q alone is below the source at this cut, so its preceding
domination is not permanent. The third companion gives domination
and a bounded neighboring-state return. The outgoing guards of this
new triple are not claimed closed.

## What recurrence would suffice

Strict value decrease at every macro is unnecessary. Fix the original
n,R and an eligible companion m, and assume H(R). Suppose an
infinite proposed walk has checkpoints with unbounded actual companion
clocks and S=3^a P+b in L5498's nine bounded modes. Eventually
P is1 or2. Every such positive integer S is at most134, so
rho(S)<=135<R for the originals here, a contradiction to an unpaid
source. The same argument allows a fixed finite collection of eligible
companions if actual clocks are unbounded along a recurring label.
It does not permit restarting a companion's clock on each return.

The even-run checkpoints proved above also have direct domination by
the old companion. Its clock advances by the full actual even-run
length, with no label reset. Thus a complete selector returning to
these bounded or dominated checkpoints would exclude indefinite
residence without a value decrease on X or a common valuation for
C and X. Such a selector is not proved: after P becomes odd the
new source/old-center relation is explicit, but its full next guard
classification remains open. Finite smaller shadow lengths outside
L5498 and other original branches are also retained.

## Integrality, controls and exact standing

Every guard refers to one original positive integer. Varying lifts
prove existence of each finite language; they do not prove extinction
for one fixed original. The original mass and signed terminal flux
are unchanged until a literal merger or absorption. A protected
checkpoint, a center calculation or a binary cylinder weight does not
remove mass.

The four complete native control cycles through5,17 for3x-1 and
13,17 for5x+1 retain positive mass. At the original n=3 mod4
entry their first native image is even, so the required plus-three
OO guard already fails. The companion ranks, odd-letter constants,
positive-center inequalities and guards are specific to this map;
the formal return words are not applied to the controls.
The comparison also uses the native1,2 cycle's one O per two steps.
For3x-1,1 instead has an O at every step, so the same source-center
bound does not hold. For5x+1, the positive odd-step bound is3x,
and its affine coefficient is5; the displayed coefficient comparison
cannot be transferred unchanged.

The displayed identities and the unbounded positive-center comparison
are author-recorded proofs. The finite exceptions and calibration
domains of executable evidence are stated on its page. The complete
outward selector, general supplier and fixed-original exhaustion are
open. No whole-target solution or independent tier is asserted.
