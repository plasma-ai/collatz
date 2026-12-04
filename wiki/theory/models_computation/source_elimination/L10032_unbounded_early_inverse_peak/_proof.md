---
name: theory/models_computation/source_elimination/L10032_unbounded_early_inverse_peak/_proof
desc: "No fixed excursion cap covers cheaper donors at source cut four, even within an actually paid binary re-entry guard."
tags: []
sources: []
created: "2026-10-29T12:08:54Z"
updated: 2026-10-29T12:21:15Z
---

# theory/models_computation/source_elimination/L10032_unbounded_early_inverse_peak/_proof

***

## Standing and a finite positive comparison

This proof is author-recorded. The family and entry clocks are supplied
by [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511]].
Use shifted values W=x+1, canonical prices Q positive even and prime
to 3, and the inverse rules E:2W-1 and O:2W/3 when integral.

The positive comparison original is n_v=27, R_v=28. Its fourth iterate
is 47, with shifted value 48. The nine smaller canonical heads are
1,3,7,9,13,15,19,21,25. Their complete orbits enter 1 and avoid 47;
their union is the forward-invariant finite set

    {1,2,3,4,5,7,8,9,10,11,13,14,15,16,17,19,20,21,22,
     23,25,26,29,32,35,38,40,44,53,80}.

Direct native iteration also shows that 47 reaches 1, so 47 is not
periodic. The shared evidence checks all these finite orbits. No
assumption of the Collatz conjecture enters this comparison.

## A complete finite inverse tree

For an inverse word of length s and O count o from H(R)=(27R+12)/16,
write W(R)=aR+b. Then a=2^(s-4)*3^(3-o)>0. At the root and after
one letter, b may be positive but a>1. The only native two-letter
starts at R=28 are OE and EE, giving 9R/4 and 27R/4 respectively.
Thus b=0 at depth two. Thereafter E sends b to 2b-1 and O sends
it to 2b/3, so b<=0.

Fix an integer P>=7. Build the full native inverse tree at R=28,
retaining every node for which a<=P at every prefix, and record each
first boundary edge a>P. Include both legal inverse letters: there
is no depth or odd-count limit. A unit 1 modulo 3 may be stopped
after testing its canonical endpoint, because every later E preserves
that unit and makes W odd; O is never legal, and no subsequent
canonical endpoint can occur on that tail.

Every retained virtual value satisfies 2<=W(28)<=28P. This follows
from b<=0 after depth two, and from the root and one-letter values
48,32,95 at the earlier depths. Distinct inverse paths cannot reach
the same ordinary integer: if their lengths differ, deterministic
forward iteration would make the target 47 periodic; if their lengths
agree, their native words agree. Therefore there are at most 28P
nodes. This proves finiteness without a computational stopping cap.
Let o_max be their maximum O count, so o_max<=28P.

At a canonical endpoint, the finite nine-head check gives W(28)>=28.
For b<=0 this implies a>=1. Hence for every R>=28,

    W(R)-R=(a-1)*(R-28)+(W(28)-28)>=0.                (4)

The exceptional earlier nodes have a>1,b>0 and obey the same price
conclusion directly. No retained canonical endpoint becomes cheaper
when the original price R increases.

## Transfer to an actual large original

Set k=o_max+1. Impose R=28 mod3^k. For every retained word,

    W(R)-W(28)=2^(s-4)*3^(3-o)*(R-28),
    v3(W(R)-W(28))=v3(R-28)+3-o>=1.                (5)

Every L5511 price also satisfies R=28 mod32. Thus
v2(W(R)-W(28))>=s+1. Equations (5) and this parity bound preserve
integrality, every ternary unit and every canonical endpoint test.
Inducting from the integral root therefore transfers all and only
the legal O choices in the retained tree to the actual original.
Every actual inverse step remains positive, since W starts at least
2 and a legal O or E preserves that condition.

Only E can cross a coefficient boundary a>P. For its parent,
|b|<=28P, including the few early positive constants. Therefore the
boundary has |b|<=56P+1, whereas its positive a-P is at least
1/(16*3^o_max). Consequently

    R>16*(56P+1)*3^o_max                             (6)

ensures aR+b>P*R on every boundary. Any actual inverse path with
shifted values at most P*R throughout must stay in the retained
tree or enter a harmless unit-one tail. Equation (4) excludes a
cheaper canonical endpoint in either case. This is a complete
bounded-peak conclusion, not a finite-depth search claim.

## Ternary price guard and binary re-entry guard

Write N_j=181549864782+188286357654*j. As in the elementary lifting
calculation v3(4^m-1)=1+v3(m),

    v3(2^N_j-2^N_jprime)=24+v3(j-jprime),
    v3(R_j-R_jprime)=1+v3(j-jprime).                 (7)

Also R_j=1 mod3. Digit lifting in (7) shows that j->R_j extends to
a bijection from Z_3 onto 1+3*Z_3. Indeed each next parameter digit
gives a distinct next price digit, and all three are obtained. Thus
R_j=28 mod3^k specifies exactly one residue r_k modulo 3^(k-1).

Independently impose j=j* mod2^117, j*=326211293769454532.
The elementary binary valuation identity is

    v2(3^A_j-3^A_jprime)=4+v2(j-jprime).              (8)

It fixes all 121 actual terminal bits of x_0=3^A-10. The donor
z_0=3^(A+13)-1 has the correspondingly fixed native bits too. Exact
121-step affine replay at j* gives, in the shifted relation
u*(z+1)=v*(x+1)+g with u=3^max(-e,0), v=3^max(e,0),

| Relative clock | e | g |
|---:|---:|---:|
| 63 | 1 | 0 |
| 64 | 1 | 0 |
| 119 | 1 | 0 |
| 120 | 1 | -1 |
| 121 | 0 | 0 |

At 121 the source and donor odd counts are 69 and 56, and their
common affine constant is 1648691966868149746225273614651054085.
Thus the matching leading powers and constants prove a literal
meeting for every parameter in this binary guard. The shared evidence
computes both native residues and the relative recurrence directly.
The power head 2^(A+13)-1 enters z_0 after A+13 O letters. Both
full clocks are therefore N+157 and A+134. Its price is affordable:

    2^(A+13)<2^(N-1)<R,

using N=3(A-2)/2 and the family's large positive A.

The Chinese remainder theorem combines the coprime parameter moduli
2^117 and 3^(k-1). There are infinitely many nonnegative ordinary
representatives, with R_j tending to infinity, so (6) holds for
infinitely many of them. Each j is fixed before the native replay.
These are positive originals with a later actual payer; no infinite
positive survivor is extracted from independent finite lifts.

## Quantitative choice of ordinary parameters

Put L=2^117*3^o_max, let 0<=r<L be the least simultaneous CRT
representative, and choose j_P=r+(P+1)*L. This satisfies (6).
For completeness, 3^(28P)<2^(45P) and 56P+1<2^(P+3) for P>=7,
so the right side of (6) is less than 2^(46P+7). Meanwhile
R_j>2^(N_j-1) and N_j>=N0+DN*(P+1)>46P+8.

As 2*DA<2^38, P+2<=2^P and A0<DA, one has

    A_j<2*DA*(P+2)*2^117*3^(28P)
       <2^(155+46P)<=2^(70P),       P>=7.

The j_P are unbounded, since j_P>=(P+1)*2^117, so infinitely many
distinct ordinary originals occur. For each, any payer to source
cut four must have peak/R>P>(log2 A_j)/70, or there is no payer
to that cut. This lower bound does not exclude a growing allowance.

## Exact finite instances and controls

At P=32 the complete virtual tree has 72 nodes, 20 boundary edges
and o_max=7; its parameter guard is j=1349 mod2187. At P=1024 it
has 2702 nodes, 780 boundary edges and o_max=32, giving
j=1561095059308109 mod3^32. Recomputing every edge gives threshold
R>=28 in both finite examples; the uniform proof uses (6).
The prescribed construction at P=1024 gives

    j=315862229302457373469187831606755149613019353029628868.

The evidence retains its exact A,N, full clocks and binary states,
and checks every transferred ternary unit. No truncated inverse search
serves as a nonpayment certificate.

The obstruction is a negative statement about one specified early
cut. It does not rule out a global adaptive-cut supplier, a larger excursion
depending on the source, or rank descent. Its small positive
comparison orbit is used explicitly; freely chosen rational words
would not supply (4). The positive cycles of 3x-1 and 5x+1 do not
conflict with this conclusion. In those maps the shifted inverse
rules change to E:2W-c and O:2W/a for W=(a-2)x+c.
