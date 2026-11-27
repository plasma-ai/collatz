---
name: theory/models_computation/source_elimination/L5488_critical_guard_returns/_proof
desc: "The original compiler head, exact integer-state transitions and a translation return prove the recursive word families."
tags: []
sources: []
created: 2026-10-27T02:20:00Z
updated: 2026-10-27T02:20:00Z
---

# theory/models_computation/source_elimination/L5488_critical_guard_returns/_proof

***

This proves [[theory/models_computation/source_elimination/L5488_critical_guard_returns/_index|the same-companion return families]].

## Integer-state transition

At positive odd checkpoints suppose X=2^h Z+c, with h>=0 and c>=0
an integer. If the source's actual odd gap is g, put

    Z'=(3Z+1)/2^g,       N=3c+1-2^h,       s=h+g.

Then 3X+1=2^s Z'+N. For N>0 let v=v2(N).
If v<s, the actual companion gap is a=v and the successor is
(h',c')=(s-v,N/2^v). If v>s, it is a=s and the successor is
(0,N/2^s). The former carry is odd and the latter even. These formulas
follow from the valuation of a sum with unequal valuations; they force
the native companion word on the whole actual source guard.

If v=s, set d=N/2^s and b=v2(Z'+d). The exact successor is instead

    a=s+b,       X'=(Z'+d)/2^b,       b>=1.

This fractional case is not replaced by a=min(v,s). If N=0, the next
source O and companion O followed by h even divisions merge. Negative
N is outside the positive-carry transition used here.

At h=0, c is positive even. Write c=2^s d with d odd. The complete
translation rule specializes to

    g<s: X'=Z'+3c/2^g,       v2(c')=s-g;
    g>s: X'=2^(g-s) Z'+3d;
    g=s: X'=(Z'+3d)/2^b,     b=v2(Z'+3d)>=1.

Thus a fixed original cannot remain forever in positive translation
mode: while that mode persists, the positive integer v2(c) strictly
decreases. Exiting the mode is not absorption or a rank payment.

## Original entry

The initial packet forces n=2^21 K-5, K>=1. Set m=(3n+11)/4.
Direct iteration gives

    T^(21)(n)=3^14 K-5,
    T^(13)(m)=2^6(3^14 K)-1.

The words are (OOE)^7 and O^13 respectively. The remaining source
OOEOE and three companion O steps carry the actual odd checkpoints to

    Z=T^(26)(n),       X=T^(16)(m)=256Z+895.

For example the paired gaps from (6,319) are (1,1),(2,1),(2,1),
giving (6,447),(7,639),(8,895). They use unequal valuations in the
displayed transition. The next source O, present in each full word,
supplies the ending odd checkpoint.

Since 3|n, K=1 mod3, so v3(m+1)=1 and

    rho(n)=n+1,       rho(m)=(2/3)(m+1)=(n+5)/2.

Every guarded n is at least 2^21-5>3, proving strict rank payment and
positivity without dropping exceptional small parameters.

## The two relative states

The source/companion odd-gap pairs of P are

    (1,1),(2,1),(1,1),(2,1),(1,1),(2,1),(1,2),(2,1),
    (1,1),(2,1),(1,2),(2,2),(1,3),(1,2),(2,2),(1,1),
    (1,1),(2,1),(1,1),(2,2),(1,4),(2,1).

They send (8,895) to (7,219). Those of Q are

    (1,1),(1,2),(1,1),(2,1),(1,2),(2,1),(1,1),(2,1),
    (1,1),(1,1),(1,1),(1,1),(2,2),(1,1),(1,1),(2,1),
    (1,1),(2,3).

They send (7,219) to (8,895). At every displayed step N>0 and
v2(N)<h+g, so the transition proves the whole companion parity guard.
P has clocks 32/33 and 22 odd letters on each side; Q has clocks
24/23 and 18 odd letters each. Hence B=QP is a 56/56 return with
40 odd letters on each side. The literal A return has clocks 4/4 and
three odd letters each. The terminal V has clocks 10/17 and seven
odd letters each. These last two facts, including their native parities,
are the loop and terminal proved in
[[theory/models_computation/source_elimination/L5487_fixed_excess_return/_index|L5487]].

## Return through translations

The C word pair on the card has 33 odd letters and length 49 on each
side. Reading its paired odd gaps by the same rule gives this complete
sequence of (h,c):

    (8,895),(8,1215),(9,1695),(9,2287),(10,3175),
    (11,4251),(11,5353),(10,3503),(10,4743),(11,6603),
    (11,8881),(11,6149),(8,1025),(7,705),(6,497),(5,357),
    (4,65),(3,45),(0,8),(0,6),(1,9),(1,13),(2,19),
    (2,27),(3,39),(3,55),(4,79),(4,111),(5,159),(5,223),
    (6,319),(6,447),(7,639),(8,895).

All have N>0 and unequal valuations. In particular the transition
(3,45)->(0,8) uses v>s, which the strictly separated-even ancestor
recognizer does not retain. The next g=2 gives (0,6); another g=2
gives (1,9). Six source gap pairs (1,2), with companion gaps (1,1),
raise the critical height to seven, and a final source gap 2 gives
(8,895). Thus C is an actual return of the same two orbits through
two translation states.

## Composition, guards and limits

Each C leaves the entry relation fixed; P changes it to (7,219);
each A or B preserves that relation; V merges it. Therefore all words
on the card are literal mergers with the same original m. Totalling
clocks gives a companion length two less than the source's, and an odd
count one less. Their affine companion is always (3n+11)/4.

Any finite source word determines one binary residue class. All the
words here start with O and have arbitrarily large positive realizations.
CRT with 3|n therefore gives infinitely many originals for each j and
sigma. No compatible infinite binary branch is called a positive integer.

The shortest P-family witness is

    n=1310867124605054615547, m=983150343453790961663,
    clocks 68 / 66, meeting 39363769840756282008473.

It differs from the single one-EOE seed before that seed's merger and
has no forward rank decrease through its own merger. The j=1 C-family
witness has n=969882043383170695800285164151504891 and
m=727411532537378021850213873113628671, at clocks 117/115.
Early payment is checked for the retained witnesses; it is not asserted
for every binary lift of the entire mixed family.

The source affine centers of A and B are respectively 19/11 and
2977813141172655751/1726515409288428695. One actual B followed by
twenty A returns raises v2(11Z+19) from 3 to 82 at B. The parameter
that decreases by four on A alone cannot rank all these returns.

All transitions keep the initial rank threshold and original atom
4/(n+1)^2, since n=3 mod8 and 3|n. Literal reassignment conserves
that atom; no intermediate reset is counted as absorption. The +1 in
N and the initial OO guard are specific to 3x+1. Complete native
3x-1 and 5x+1 cycles retain positive mass in the evidence. Outward
fractional and signed guards are still open, as the card's Roadmap states.
