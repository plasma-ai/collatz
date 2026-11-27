---
name: theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_proof
desc: "Full-language Legendre reduction, an explicit infinite tail and complete finite continued-fraction exclusion of the dyadic P/R/V return class."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_proof

Suppose the cycle in the [statement](_index.md) exists and take its primitive
period. All logarithms are natural. Every structural assertion below concerns
one ordinary positive integer cycle, with all its first returns to the same
set J_H. Neither a rational cycle nor an arbitrary family of words is a source.

## The unconditional structural input

Use only the unconditional clauses of
[[theory/g0_cycles/L2914_unguarded_integral_return_fold/_index|L2914's statement]]:
its fold, rank rotation, tile grammar, totals and estimates.
In h-coordinates its first-return words are P=(1,2), R=(1,3,1), V=(1,3,1,1).
In w=(h+5)/8 the exact rows are 9w/8, (27w+7)/32, (81w+5)/64.
The V row splits into (9w+5)/8 followed by (9w-5)/8. Folding every upper
R-input w above (8z+5)/9 to 3(w+1)/4, where z is the greatest expanded
vertex before folding, gives n distinct ordinary integer vertices.

The complete transformed word is tiled by P,R,AB,DB,AEB. Its rows are

| Label | Exact row |
| --- | --- |
| P | 9w/8 |
| A | (9w+5)/8 |
| B | (9w-5)/8 |
| R | (27w+7)/32 |
| D | (27w+24)/32 |
| E | (27w+9)/32 |

The physical odd period K, exponent sum A, down count c, physical minimum m,
and folded width Delta satisfy

    K=2n+c, A=3n+2c, gcd(n,c)=gcd(A,K)=1,
    9/22<c/n<1/2, m>=47, Delta<2m/27.               (1)

The successor ranks rotate by c modulo n. Thus the binary up/down skeleton
is mechanical with slope c/n, at most l+1 length-l factors, and at least
floor(9l/22) down symbols in any such factor. No bound on the number of
folds is used. The ordinary unit-forcing identity is

    0<Lambda=A log2-K log3
       =c log(4/3)-n log(9/8)
       =sum_(i=1)^K log(1+1/(3x_i))<K/(3m).         (2)

Repeated complete length-l contexts have the same affine carry and linear
coefficient 3^J/2^E, with J>=2l+floor(9l/22). Distinct starting vertices
have distinct terminal vertices, since the source is primitive. Subtracting
their exact equations shows that the nonzero integer terminal difference
is divisible by 3^J. Consequently, if the number p(l) of complete contexts
is less than n, then

    Delta>=3^(2l+floor(9l/22)),
    m>S_l=(27/2)3^(2l+floor(9l/22)).                 (3)

The ordinary-integrality requirement in (3) cannot be replaced by rational
integrality at selected phases.

## A sharper complete-language count and the Legendre reduction

The [direct grammar proof](grammar.md) retains all five tiles, including
every D and E decoration, and establishes

    p(l)<C_l=(16/5)(l+1)25000^(l/22), l>=1,
    p(3)<=29, p(4)<=56, p(5)<=104.                  (4)

It also proves from (3)-(4) that for every n>=30,

    m>(25/4)n^2.                                   (5)

For completeness, the tail n>=101 follows from C_4<101, C_5<192,
S_4>(25/4)192^2, and S_(l+1)/S_l>=9 while
(C_(l+2)/C_(l+1))^2<784/225<9. The short counts cover 30<=n<=68
with l=3 and 57<=n<=206 with l=4. The intervals overlap.

By K<5n/2, log2>2/3, (2), and (5),

    0<A/K-log_2(3)<1/(3m log2)<1/(2K^2).

The fraction A/K is reduced by (1). Legendre's elementary continued-fraction
criterion therefore makes it an upper regular convergent of log_2(3) for
every n>=30. No published period floor or effective measure is used.

## The explicit infinite tail

The unconditional context bound in
[[theory/g0_cycles/L2916_full_fold_language_consumer/_proof|L2916]] gives,
for Q_t=26(22t+7)25000^t and integer t>=1,

    n>Q_t ==> m>(27/2)3^(53t),
    n>=N0=25000^50 ==> m>n^(11/2).                  (6)

Here a sharper exponent is needed for the unbounded range. We claim

    n>=25000^602 ==> m>n^(229/40).                  (7)

Choose the largest integer t with Q_t<n. Since
26(22*600+7)<25000^2, one has t>=600. Also n<=Q_(t+1).
The exact integer comparisons

    3^2120>2^14*25000^229,
    26(22*600+29)25000<2^34,
    14*600>34*229,
    2^14*31^229>32^229

prove, at t=600 and then by induction, that

    2^(14t)>[26(22t+29)25000]^229.

Indeed the ratio between successive left-to-right quotients is
2^14((22t+29)/(22t+51))^229, greater than
2^14(31/32)^229>1 for t>=600. Raising (6) to the fortieth power proves
m^40>n^229, which is (7).

For n>=2^65536,
[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index|L2919]] applies
to (2), because 0<c<n/2 and Lambda>0. It gives

    Lambda>(37/42)exp(-12288)n^(-14/3),
    m<(35/37)exp(12288)n^(17/3)<exp(12288)n^(17/3).  (8)

If n>=2^327680, then n>25000^602 and

    log n>(2/3)*327680>12288*120/7.

Since 229/40-17/3=7/120, (7) contradicts (8). Therefore

    n<2^327680.                                    (9)

All infinite estimates are explicit and elementary apart from the directly
proved rational-integral argument of L2919. Its hypotheses are included;
there is no missing analytic threshold.

## The finite continued-fraction certificate

The retained exact checker covers all upper convergents with

    K<=(5/2)2^327680.

This exceeds the bound required by (1) and (9). It uses rational intervals
for log2 and log3 at scale S=2^1048576. To construct them rapidly but
exactly, for b=2 or 3 and R=524320 define

    P_b=b^(2R), Q_R=prod_(j=0)^(R-1)(2j+1),
    T_b=sum_(j=0)^(R-1) [Q_R/(2j+1)] b^(2(R-1-j)).

Then 2bT_b/(Q_R P_b) is the first R terms of log((b+1)/(b-1)). The
positive omitted tail is bounded above by

    2b/((2R+1)(b^2-1)P_b).

Take the floor of S times the truncated rational sum for the lower endpoint;
add one and the ceiling of S times this tail for the upper endpoint. The
tree recursion used to compute P,Q,T has leaf

    (P,Q,T)=(b^2,2j+1,1),

and joins consecutive blocks by

    P=P1P2, Q=Q1Q2, T=T1 Q2 P2+T2 Q1.

These are exact integer operations. The checker tests this recursion against
direct rational sums on small inputs before using the large precision.

Writing the log intervals as lo2/S<log2<hi2/S and lo3/S<log3<hi3/S,
the ratio log_2(3) lies strictly between lo3/hi2 and hi3/lo2.
At every continued-fraction step the two endpoint floors agree. Reciprocal
updates reverse the endpoints. The checker fails if a digit is not fixed;
it never substitutes an approximate digit. It certifies 191335 common
digits, through the first denominator above the stated cap. That last
digit is also the successor partial quotient for the final admitted
convergent.

There are two finite comparisons.

For 30<=n<N0, compute n=2K-A, c=2A-3K. For every upper convergent in
the required slope range, choose a length l certified by (4), using the
largest l with C_l<n or one of the three exact small counts. The comparison
C_l<n is performed as

    [16(l+1)]^22 25000^l < (5n)^22.

Put J=2l+floor(9l/22). The checker verifies for each of the 208 candidates

    (A lo2-K hi3)*81*3^J>2K S.                     (10)

This contradicts Lambda<2K/(81*3^J), from (2)-(3). The least certified
integer ratio in (10) is 71, at (A,K,n,c)=(485,306,127,52), l=5.
The chosen logarithm intervals make every lower defect in (10) positive.

For n>=N0, no huge term-by-term exponentiation is needed. Every certified
partial quotient is less than 2^32; the largest is 698813. This is the
statement's continued-fraction clause; it does not use the cycle supposed
above. If A/K is a convergent and a_next its successor partial quotient,
the elementary bound

    |log_2(3)-A/K|>1/((a_next+2)K^2)

follows from the complete quotient formula, since its next complete
quotient is less than a_next+1 and the preceding denominator is less than K.
For upper convergents this yields

    Lambda>log2/((a_next+2)K),
    m<(25/8)(2^32+2)n^2<2^34 n^2.

But (6) gives m>n^(11/2), and N0^7>2^68. These bounds contradict one
another throughout this range. The scan checks the successor digits of
95456 upper convergents in this larger range, including harmless excess
cases near the denominator cap.

The cap and its successor digit are essential. A finite prefix lacking
them would not establish the asserted range. No cached success, floating
point logarithm, or source table is used.

## The small expanded periods

Only 1<=n<30 remains. Enumerate the integer pairs (n,c) with
9n<22c and 2c<n. Use exact rational log intervals to certify the sign of
Lambda=(3n+2c)log2-(2n+c)log3. A nonpositive sign contradicts (2).
For the 32 positive cases, (2) gives m<K/(3Lambda); every case forces

    m<=1192.

The largest cap occurs at (n,c,K,A)=(17,7,41,65). Independently iterate
the ordinary accelerated odd map from every odd integer 3<=x<=1191
until it falls strictly below its starting value. Every input does so;
the longest such first descent uses 51 odd steps. These are exact integer
trajectories, and the finite loop fails if any input does not descend
within its declared 10000-step safety bound. Since m>=47 by (1), every
possible minimum has been covered and contradicts minimality.

This exhausts (9), proving the stated exclusion.

## Controls, dependency scope, and the remaining whole-target gap

The sign of (2) uses positive unit forcing in 3x+1. For 3x-1 the analogous
logarithmic defect is negative, so the integer sign argument does not
exclude its cycles through 5 or 17. The 5x+1 cycles through 13 and 17 do
not satisfy these rows or logarithmic identities. The evidence retains
their literal accelerated cycles. The rational P/R/V controls obey the
combinatorial grammar but fail ordinary integer spacing in (3).

This proof excludes exactly the common-height literal first-return class in
the statement. It neither places every positive countercycle into that
class nor excludes a general W return or arbitrary old suffix. The
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|whole-target
descent-state representation]] still needs its complete-context and height
supplier. Those are mathematical gaps, not finite cases left in this theorem.
