---
name: theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/_proof
desc: >-
  Six exponent runs separate fixed low-rank arithmetic from an explicit
  adaptive pair certificate, including constant and zero linear forms.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/_proof

***

Write kappa(x)=|x|/(2^(v_2(x))3^(v_3(x))) for nonzero rational x.
For an ordinary nonzero integer, kappa(x) is an integer at least one.
For x=N/D with D coprime to six, it is core(N)/D, irrespective of
whether that fraction was reduced. Exact zeros have no core and are
retained as relations.

## A family with two independently fixed boundaries

Fix integers F,H>=2 and use the cyclic exponent word

    1^F, 2, 1^n, 2^m, 1, 2^H.                         (1)

Here superscripts denote repetition. Its length and exponent sum are

    K=F+n+m+H+2,       E=F+n+2m+2H+3,
    n=2K-E-F-1,        m=E-K-H-1.                     (2)

For 2^E>3^K, the affine return has a unique positive rational fixed
point a. Put D=2^E-3^K. Its cyclic values have odd integer numerators
over the common denominator D. Indeed, if S_j is the sum of the first
j exponents, the starting numerator is

    N_0=sum_(0<=j<K) 3^(K-1-j) 2^S_j.

The same formula at every cyclic starting point gives all the rows
3N_i+D=2^(e_i)N_(i+1). Both D and each N_i are odd, and D is coprime
to three. Thus the assigned exponents are the actual two-adic
valuations. These are shared rational values in one actual matching,
not independent lifts of the rows.

Index a by zero. The values in the first and last fixed runs are

    x_j=(3/2)^j(a+1)-1           (0<=j<=F),
    x_(-b)=1+(4/3)^b(a-1)        (1<=b<=H).           (3)

Immediately after the first run, the next exponent is two. Thus
v_2(x_F+1)=1, and (3) gives

    v_2(a+1)=F+1.                                    (4)

Immediately before the last H exponents, the preceding exponent is
one. Its successor x_(-H) is 2 modulo three, since 3x+1=2x_(-H).
Consequently v_3(x_(-H)-1)=0 and

    v_3(a-1)=H.                                      (5)

Residues and valuations here are those of rationals with denominator
coprime to six. No integrality of a is assumed.

## Prescribe the least ranks and their finitely many forms

Consider the two lists of affine functions

    (3/2)^j a + ((3/2)^j-1)       (j>=0),
    (4/3)^b a + (1-(4/3)^b)       (b>=1).             (6)

All their slopes are distinct: an equality between the lists would
give 3^(j+b)=2^(j+2b), impossible for b>=1. Within each list slopes
strictly increase. Let the R smallest slopes, in order, be A_j, and
write their intercepts C_j. This is a fixed finite list, independent
of a, F, H, n and m. Put T=max A_j.

Choose F,H large enough to include these phases in (3), and to satisfy

    (3/4)(3/2)^F > T,       (2/3)(4/3)^H > T.         (7)

Further increases of F and H preserve these properties.
The endpoints of the middle block 1^n,2^m are

    u=(3/4)(3/2)^F(a+1)-1/2,
    z=(2/3)(4/3)^H(a-1)+1/3.                         (8)

For large a, both exceed every selected value. Along 1^n values
increase; along 2^m, while above one, values decrease. Since z>1,
all values in that block are at least min(u,z). All the remaining
values are in (3). Distinct slopes imply that their order eventually
agrees with their slope order. Thus, for large a, the actual R least
values of the whole cycle are exactly

    y_j=A_j a+C_j      (1<=j<=R),                     (9)

and a itself is the minimum.

For each prescribed integer coefficient vector c define

    A=sum c_j A_j,       C=sum c_j C_j,
    V=Aa+C.                                         (10)

There are finitely many such forms. When A!=0 and C!=A, increase F
until

    v_2(A)+F+1 > v_2(C-A).

When A!=0 and C!=-A, increase H until

    v_3(A)+H > v_3(C+A).

These are finitely many finite requirements. Equations (4)-(5) and
the unequal-valuation rule for a sum then give

    v_2(V) = v_2(C-A)         if C!=A,
           = v_2(A)+F+1      if C=A;
    v_3(V) = v_3(C+A)         if C!=-A,
           = v_3(A)+H        if C=-A.                (11)

Thus both valuations are fixed throughout the family once F,H have
been chosen. As a tends to infinity, |Aa+C| and hence kappa(V) tend
to infinity for every A!=0.

If A=0, the form is the fixed rational C. From (6), C is in Z[1/6].
From its expression as an integer combination of the actual cyclic
values, it is also in (1/D)Z. Since D is coprime to six, their
intersection is Z. Hence C is an integer: either zero, retained as
a relation, or nonzero with core at least one. This proves the
constant alternative rather than assuming that exact collisions
cannot occur.

## Make the minimum unbounded with controlled size

Put alpha=log_2(3), which is irrational by unique factorization.
For every sufficiently large integer t, choose strictly increasing
K_t>=t and an integer E_t such that

    1/(2t) < E_t-alpha K_t < 1/t.                    (12)

Only elementary density of an irrational rotation is needed. For
completeness, pigeonholing fractional parts gives a positive q with
0<||q alpha||<epsilon. The multiples of q alpha up to floor(1/||q
alpha||), read in the increasing or decreasing direction according
to its sign, have maximum circular gap at most ||q alpha||.
They form an epsilon net. Every tail of the original orbit contains
a translate of this finite net, so each tail meets any given open
interval. Apply this to the interval (1-1/t,1-1/(2t)); choose K_t
beyond all previous choices and take E_t=ceil(alpha K_t).

Define n,m by (2). Both tend to infinity linearly in K_t. In
particular n>F and m>=1 eventually. Put delta=E_t log 2-K_t log 3.
Then delta is positive and tends to zero. The center formula is

    a = [ (1/3) sum_(0<=j<K) exp(s_j) ]/(exp(delta)-1),
    s_j=S_j log 2-j log 3.                           (13)

The numerator is at least 1/3, so a tends to infinity. It also has
a uniform upper bound. The first run decreases s from zero. The
following isolated exponent two ends at
log((4/3)(2/3)^F)<0 by (7). In the middle block s decreases and
then increases, ending at
delta-log((2/3)(4/3)^H)<delta. The final isolated exponent one
decreases s, and the last run increases it to delta. Thus every
s_j<=delta. On a run of exponent one, exp(s_j) has ratio 2/3 and
sum at most 3 exp(delta); on a run of exponent two, reverse order
gives ratio 3/4 and sum at most 4 exp(delta). There are three runs
of each kind, so the numerator in (13) is at most 7 exp(delta)<14
for large t. Using (12), exp(delta)-1>=delta and log 2>2/3 gives

    a < 14/delta < 28t/log 2 < 42t.                 (14)

All values exceed one for large t by (3), (7)-(8). The exponent
word is primitive: its unique longest cyclic run of ones has length
n>F,1. A nontrivial repetition would repeat that run. If two cyclic
values coincided, the deterministic rational odd map and its exact
valuations would make the exponent word repeat. Hence the states
are distinct and the matching is a single primitive cycle.

Combining a tending to infinity with (11) and the constant alternative
proves the fixed-family assertion. Taking every integer coefficient
vector with a prescribed norm bound is a special case, since that
set is finite. No assertion about a coefficient bound growing with
a is made.

## The adaptive repair is an exact pair

Let u from (8) be the start of the long middle run 1^n, followed by
at least one exponent two. The same reasoning as (4) gives

    v_2(u+1)=n+1.

Its first pair difference is d=(u+1)/2, with v_2(d)=n. Since d
is an integer numerator over D, its three-adic valuation is
nonnegative. Therefore

    kappa(d) <= (u+1)/2^(n+1).

By (8) and (14), the numerator is O_(F,H)(t), whereas
n=(2-alpha)K_t+O_(F)(1) and K_t>=t. The displayed bound tends
to zero. Both states of this pair lie beyond the R least ranks by
(7)-(8). Eventually it is a nonzero core below one, proving the
constructed cycle nonintegral and supplying the stronger selection
that the fixed-prefix tests missed.

## Irregular padding and the stronger finite repair

The main family is rejected by an unrestricted pair scan. Replacing
its two long middle runs with irregular mixtures tests whether that
repair alone is enough. The literal word in
`evidence/assets/irregular.json` has K=306, E=485, and all states
above one. The exact evidence checks its complete shared cycle,
all 46665 pair differences, all 210 comparisons of pair sums on
its six least values, and the twelve-rank tuple

    V=x_0+x_300-x_305-x_303.

Every pair core exceeds one (the least is between 109/100 and 11/10),
and every six-rank four-value core is at least one. The displayed
tuple is nonzero with core strictly between 3/100 and 4/100. This
is a finite counterexample to the repair combining all pairs with
six low ranks. It is not an all-rank-bound theorem for that hybrid.

There is also an exact matching description of the pair valuations
for any primitive word using only exponents one and two. For two
distinct phases, let L be their common forward exponent length,
S its exponent sum, and H their common backward exponent length.
Then

    v_2(x_i-x_j)=S+1,       v_3(x_i-x_j)=H.          (15)

At the first forward mismatch the two states are 3 and 1 modulo
four, because their exponents are one and two. Their difference
has two-adic valuation one. Pulling it back through the common
rows adds S. At the first backward mismatch, the two incoming
exponents give current values 2 and 1 modulo three. The difference
has three-adic valuation zero, and the common H rows add H.
Primitivity guarantees both mismatches occur. The evidence checks
(15) on every pair of the irregular comparison. Hence its all-pair
test keeps exact common past and future, not independently chosen
residues. A corresponding uniform four-value estimate is absent.

## Scope, controls and remaining implication

Literal +1 and multiplier three determine the affine fixed points
-1 and 1 in (3), the independent boundary valuations, and the
critical ratio in (12). Positivity and one connected cycle have
been proved, but the values are rational, with a nonintegrality
certificate outside the inspected prefix. They are not ordinary
integer counterexamples to L526.

Every ordinary integer linear form on an ordinary integer cycle is
zero or has core at least one, for either forcing sign, multiplier
five, and the offset-59 clearing as well. Those controls therefore
survive automatically; the finite evidence checks their literal
maps. The theorem refutes a proposed stronger rational supplier
with fixed ranks and finitely many forms. A supplier that can inspect
arbitrary ranks rejects this very family by the displayed pair.
The general adaptive four-value supplier, and the unit-specific
integer recurrence supplier, remain open.
