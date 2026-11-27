---
name: theory/models_computation/L5842_fixed_row_first_returns/_proof
desc: "Uncancelled excursion identities, certified logarithm bounds and exhaustive fixed-row reductions."
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# theory/models_computation/L5842_fixed_row_first_returns/_proof

***

This is an author-recorded proof with one explicit published premise
and a retained exhaustive finite census. It is not an independent
audit of that premise or a proof of return existence.
All logarithms on this page are natural logarithms.

## Exact boundary equations

Write z=x+3=w2^L3^K, gcd(w,6)=1, and W=2L+3K. At positive
boundary inputs L<=2, the raw rows and shifted offsets are

| Row | Guard | (a,b,D) in z'=(3^a z+D)/2^b |
| --- | --- | --- |
| u | L=0, w3^K=3 mod4 | (1,2,3) |
| p | L=0, w3^K=1 mod4 | (0,2,7) |
| o | L=1 | (1,1,-2) |
| op | L=2 | (1,3,12) |

Between rows the packet ou sends z to 9z/8 while L>=3. These
identities and the fact that zero offset occurs only for a pure
packet word are
[[theory/models_computation/L5840_rough_unit_boundary_grammar/_index|L5840's exact boundary inputs]].
An intermediate o inside a packet or an op row has rough unit
3z/2-1, larger than the unit at that row's input. Thus grouping
does not hide a first return to a smaller or equal starting unit.

For two rows g,h separated by t packets, put
A=a_g+a_h+2t and B=b_g+b_h+3t. A same-unit endpoint obeys

    w Delta = D,
    Delta=2^(B+L_2)3^K_2-2^L_0 3^(A+K_0),
    D=3^(a_h+2t)D_g+D_h2^(b_g+3t).

No coefficient, including the p-row's 7, is cancelled modulo w.
Among row pairs D=0 only for g=o,h=u,t=0, which is a packet
and not two raw rows. Indeed the state after that o does not
have L=0 as a raw u requires.

## Two-row reduction

The offset satisfies |D|<=132*9^t. If the intermediate rough unit
w_1>w, its factorization after the intervening packets gives

    w_1 2^(b_g+3t+L_1)3^K_1
       =3^a_g w2^L_0 3^K_0+D_g,
    8^t < 12*3^K_0.

Let X=A+K_0-K_2 and Y=B+L_2-L_0. For K_0>=6, Y>=1,
X>=1 and Lambda=Y log2-X log3 is nonzero. Dividing the exact
offset equation by its starting term gives

    |Lambda| <= 264*3^(-K_0),
    X < 2.05665 K_0+4.391.

Here |log(1+u)|<=2|u| is valid since |u|<=132*3^(-K_0)<1/2.
If X<=0 the first inequality is impossible since Y>=1. The bound
on X follows from the packet inequality and A<=2+2t. Both decimal
constants are the indicated terminating rational numbers rounded
upward, not floating approximations used as inequalities.

The certified logarithm procedure below excludes X>=41. For
1<=X<41, continued-fraction best approximation gives

    |Lambda| >= |19 log2-12 log3| > 264/3^9.

Hence K_0<=8, including K_0<6, and 8^6>12*3^8 gives t<=5.
Within this complete box the integer equation is enumerated as
follows. For each raw pair and K_0,t, put R=2^L_0 3^(A+K_0).
Every possible endpoint satisfies 2^(B+L_2)3^K_2<=R+|D|;
enumerate all nonnegative L_2,K_2 under this inequality. Require
Delta|D, w=D/Delta>0 and gcd(w,6)=1, then replay both rows and
exactly t packets literally. There is no valuation-depth cutoff.

The equation's solutions in the reduced box are
1,3,6,7,9,33,42,78,186,249. Requiring w_1>w leaves exactly:

| x_0 | (g,t,h) | w | w_1 | W_0 -> W_end | Endpoint |
| --- | --- | --- | --- | --- | --- |
| 7 | (o,0,o) | 5 | 7 | 2 -> 4 | 17 |
| 33 | (op,0,u) | 1 | 5 | 10 -> 7 | 9 |
| 42 | (p,0,p) | 5 | 13 | 6 -> 0 | 2 |
| 78 | (p,0,o) | 1 | 11 | 12 -> 10 | 29 |
| 186 | (p,0,p) | 7 | 49 | 9 -> 2 | 11 |

Only 7 fails strict weight decrease.

## Any fixed number of rows

For k raw rows with arbitrary intervening packets, their exact
multiplicative equation is

    z_end/z_0=(3^A/2^B) product_i(1+c_i/z_i),
    c_u=1, c_p=7, c_o=-2/3, c_op=4.

At a same-unit return this product equals 2^e_2 3^e_3, where
e_2=B+L_end-L_0 and e_3=K_end-K_0-A. The logarithmic form
Lambda=e_2 log2+e_3 log3 is nonzero, since otherwise the word
would have zero offset and be a pure packet word.

Every row has z' between z/4 and 3z/2; packets increase z.
Also |log(1+c_i/z_i)|<=7/z_i on every positive row input.
Thus z_i>=z_0/4^(i-1) and

    |Lambda| < (7/3)4^k/z_0.

For k>=2, put rho=log9/log8. Let t_j be the packet count after
row j, and T_j=sum_(i<=j)t_i. Since the intermediate unit is
larger than w, at the next boundary

    9^t_j < 4*3^K_0 (3/2)^j (9/8)^T_j.

Taking logarithms and using T_j=T_(j-1)+t_j gives

    t_j < beta_k+(rho-1)T_(j-1),
    beta_k=(log4+K_0 log3+(k-1)log(3/2))/log8.

Iterating yields T_(k-1)<(k-1)rho^(k-2) beta_k.
Since A<=k+2T_(k-1), the negative part of e_3 is bounded by
K_0+k+2T_(k-1). For its positive part use
3^K_end<=z_end/w<=4*3^K_0(3/2)^k(9/8)^T_(k-1);
this gives an even smaller bound. With rho_bar=1.05665>rho,
safe rational bounds are

    |e_3| <= alpha_k K_0+gamma_k,
    alpha_k=1+(k-1)rho_bar^(k-1),
    gamma_k=k+2(k-1)rho_bar^(k-2)
                    *(2/3+(k-1)(rho_bar/2-1/3)).

Combining with z_0>=3^K_0 gives

    |Lambda| < C_k 3^(-(|e_3|-gamma_k)/alpha_k),
    C_k=(7/3)4^k.

For |Lambda|>=1 the simpler z_0<C_k already suffices.
When e_3=0 the nonzero form has magnitude at least log2.
For the other cases, the rational certification below gives the
following strict sufficient integer bounds on z_0:

| k | Bound | Q_k |
| --- | --- | --- |
| 2 | 2756 | 41 |
| 3 | 11021 | 41 |
| 4 | 286062 | 306 |
| 5 | 1144245 | 306 |
| 6 | 4576977 | 306 |
| 7 | 18307908 | 306 |
| 8 | 73231629 | 306 |
| 9 | 598362276 | 665 |
| 10 | 2393449104 | 665 |

The one-row case is L5840's direct classification.

## Certified logarithms and the published tail premise

For rational 0<=s<1, enclose log((1+s)/(1-s)) by its first N
terms 2 sum_(j=0)^(N-1) s^(2j+1)/(2j+1), with upper remainder

    2s^(2N+1)/((2N+1)(1-s^2)).

Use s=1/3,1/2 and N=180 for log2,log3. Continued-fraction
quotients for log3/log2 are accepted only when both rational
endpoints have the same floor. The resulting convergents p_j/q_j
are certified through q_j>10^13. For q_j<=X<q_(j+1),

    |Y log2-X log3| > log2/(q_j+q_(j+1))

by best approximation. Exact rational comparisons with the upper
exponential bound exclude every such interval starting at
Q=41 for the two-row reduction and Q_k as in the table. Below Q_k,
the respective lower bounds are the certified absolute forms for
(p,q)=(19,12),(84,53),(485,306). Dividing C_k by the appropriate
lower rational endpoint and rounding upward gives the table.

For X>=10^13 the external premise is Matveev (2000), Corollary
2.3, printed page 1219, with its B* replacement:
[[../library/matveev_2000_linear_forms/_index|the source card records the additive logarithmic form and its hypotheses]].
Specialize to the real field Q, n=2, alpha_1=2, alpha_2=3,
A_1=log2, A_2=log3. These satisfy the height and 0.16 floors.
Unique factorization gives nonzero Lambda. The displayed constant
C_1(2,1) is at most e*30^5*2^(7/2). Bounding e<11/4 and
sqrt2<10/7, and using the rational logarithm intervals, gives

    log|Lambda| > -600000000(1+log B*).

If X>=1 and |Lambda|<1, then B*=max(|Y|,X)<=4X. For every
k<=10, and for the two-row constants, the exponential upper
bound is smaller than this lower bound at X=10^13. The difference
is increasing thereafter: its derivative is at least
log3/alpha-600000000/X>0. These comparisons are rationally
certified in `certified_bounds.py`; no floating output supplies a
proof inequality. The published corollary is an imported premise;
its proof is not reconstructed or independently audited here.

## Complete ten-row census

The proved reduction permits the finite range x_0<2393449200.
The retained C program follows every positive boundary start in
that range, consuming complete packets and at most ten raw rows,
and stops at the first rough unit <=w. It records:

| Number of raw rows | Same-unit first returns | Nondecreasing inputs |
| --- | --- | --- |
| 1 | 5 | 3 |
| 2 | 5 | 7 |
| 3 | 5 | none |
| 4 | 8 | 15 |
| 5 | 1 | none |
| 6 | 2 | 51 |
| 7 | 1 | none |
| 8 | 0 | none |
| 9 | 3 | none |
| 10 | 1 | none |

Its 128-bit arithmetic has a proved bound. All initial K_0<=19;
the preceding packet estimate bounds every executed prefix by
fewer than 175 packets, even for starts that do not return within
ten rows. Hence z stays below
(2393449200+3)(3/2)^10(9/8)^175, with every multiply and offset
strictly below 2^127. The evidence verifies this inequality using
rationals before running the census, and rejects arguments outside
the certified range. The finite enumeration plus the global
reduction proves the stated ten-row conclusion. The 33559848
starts unfinished at ten rows remain undecided by this census.

All inputs are actual positive integers with literal guards. The
3x-1 and 5x+1 controls do not have these literal coefficients and
offsets. Neither the finite reduction nor the census asserts that
every boundary orbit returns, or that every first return uses a
bounded number of rows.
