---
name: theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_proof
desc: "Sparse exits encode their own large labels through run lengths; ordinary spacing and explicit height comparisons exclude every period."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_proof

Suppose the cycle in the [statement](_index.md) exists, and take its
primitive odd period K. Write m and X for its least and greatest odd
states, and A for its total exponent. Every context below belongs to
this one physical cycle. All logarithms are natural unless a base is given.

## A run length encodes its exit label

For a literal return W(k,r), put q=k-1 and s=r+2. The
[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|ordinary
coordinates of L2915]] give, with an odd positive integer t,

    landing = 2^s t-1,
    Y=2^(q+s)t in [3b,6b),
    Z'=3^s t in [3b+3/2,9b/2].

Consequently

    1/2 < 3^s/2^(q+s) < 3/2,
    (s-1)alpha < q < s alpha+1,  alpha=log_2(3/2).       (1)

For fixed s the open interval in (1) has length 1+alpha<2, so it
contains at most two integers q. This counts every actual exit label;
it does not replace k by an undecorated marker. The r>=24 hypothesis gives

    s>=26.                                             (2)

For the stated consequence with k>=17, one has q>=16. Since 3^5<2^8
gives alpha<3/5, (1) then implies s>25, proving (2) in this case too.

In the cyclic physical exponent word, consecutive exponents greater
than one are separated by exactly s positions: between k_i and
k_(i+1) lie the r_i final ones and the initial one of the next return.
All such separations are therefore at least 26. The minimum occurs
at an old landing, because the subsequent suffix increases and the
top state exceeds every hole. Thus

    m>=2^26-1.                                         (3)

## A complete physical context count

Let f_l count binary words of length l whose marked positions have
distance at least 26, with weight two for each marked position. Then

    f_0=1,
    f_l=1+2l                         (1<=l<26),
    f_l=f_(l-1)+2f_(l-26)            (l>=26).            (4)

The recurrence splits on whether the last position is marked.
Equivalently its term with j marked positions is
2^j binomial(l-25(j-1),j), when the upper argument is at least j.

For a binary pattern with j>=1 marks, all but its final marked
exponent have their full following gap visible in the context. Each
has at most two choices by (1). The last exponent has at most H+3
choices, since every physical x<4b gives 2^k<=3x+1<2^(H+4).
The unmarked pattern is the single all-one physical word. Hence the
number p(l) of distinct complete exponent contexts in the cycle obeys

    p(l)<=1+(H+3)(f_l-1)/2 <= (H+3)f_l/2.              (5)

This also counts contexts that begin or end inside a run, cross the
cyclic seam, or exceed one period. Cyclic admissibility can only remove
patterns from the linear count (4).

Put rho=28/25. The exact comparisons

    3*28^25>=2*25^26,
    (1+2l)25^l<=7*28^l                  (0<=l<26)

give rho^26>=rho^25+2 and, by induction using (4),

    f_l<=7 rho^l.                                      (6)

Finally 28^29<27*25^29 gives rho<3^(3/29).

## Integer spacing and the height bound

Two equal complete length-l contexts give the same affine equation
y=(3^l x+C)/2^E. Subtraction gives

    2^E(y-y')=3^l(x-x').

Primitivity makes the terminal states distinct ordinary integers, so
3^l divides their nonzero difference. Since both terminal states lie
between m and X, a sufficient contradiction is

    p(l)<K,  3^l>X.                                    (7)

The minimum's old suffix ends at a hole y with
m+1=2^s t and y+1=4*3^(s-2)t, where s>=2 and integer t>=1.
Using 3^5<2^8 gives

    64(y+1)^5<=(m+1)^8.

The maximum satisfies X<4b<3(y+1), whence

    64X^5<243(m+1)^8,
    X<2(m+1)^(8/5)<2^(13/5)m^(8/5).                    (8)

The t>=1 step uses an ordinary source. Rational first-return guards
alone do not imply it. Also X>=2b because the cycle leaves a hole
for its top excursion, so H+3<=log_2 X+2.

Take l=floor(log_3 X)+1. Equations (5)-(6) and 7rho/2<4 give

    p(l)<4(H+3)X^(3/29).                               (9)

This comparison uses all K physical phases. It needs neither a
monotone carry fold nor distinct vertices of a normalized expansion.

## Three exact period reductions

The positive forcing identity is

    0<Lambda=A log2-K log3
      =sum_i log(1+1/(3x_i))<K/(3m).                  (10)

First, [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
gives m<(2^18433/3)K^(17/3). With (8), this implies

    X<2^29496 K^(136/15),
    H+3<30000+10 log_2 K.                             (11)

Second, for K<2^65536 the
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|retained
continued-fraction certificate]] covers every reduced denominator
of A/K and its successor digit. Every such digit is less than 2^32.
If A/K=p/q in lowest terms, Legendre's contrapositive gives
p/q-log_2 3>=1/(2q^2) when it is not a convergent. For an upper
convergent the complete-quotient formula gives
p/q-log_2 3>1/((a_next+2)q^2). Thus, in both cases,

    Lambda>log2/((2^32+2)K),
    m<2^32 K^2,                                      (12)

using log2>2/3. Reducing A/K introduces a favorable squared gcd
factor; coprimality of A and K is not assumed. Consequently

    X<2^54 K^(16/5),  H+3<60+4 log_2 K.              (13)

Third, a separate short certificate below proves every successor
digit needed for q<2^23 is at most 55. For K<2^23 the same argument
gives m<32K^2, and hence

    X<2^11 K^(16/5),  H+3<16+4 log_2 K.              (14)

Here are the exact checks that (9) contradicts K in the indicated
ranges. In a dyadic bin 2^d<=K<2^(d+1), substitute the appropriate
height bound in (9), then raise p(l)/K to power 145. It suffices that

    [4(a+b(d+1))]^145 2^(15C) < 2^(e d).             (15)

The three parameter rows are

| Range starts at | C | a | b | e |
| --- | --- | --- | --- | --- |
| d=65536 | 29496 | 30000 | 10 | 9 |
| d=23 | 54 | 60 | 4 | 97 |
| d=15 | 11 | 16 | 4 | 97 |

The [evidence](evidence/_index.md) checks (15) at each initial d and
checks [a+b(d+2)]^145<2^e[a+b(d+1)]^145 there. The ratio of these
linear factors decreases thereafter, so each comparison propagates
to every larger integer d. The first row excludes K>=2^65536;
the second then excludes 2^23<=K<2^65536; the third excludes
2^15<=K<2^23. Therefore

    K<32768.                                         (16)

## The short certificate and complete finite remainder

For b=2 or 3 and R=180, sum the rational series

    L_b=2 sum_(j=0)^(R-1) 1/((2j+1)b^(2j+1)).

Its positive tail is less than
2b/((2R+1)(b^2-1)b^(2R)). These bound log3 and log2 respectively.
The continued-fraction algorithm starts with the ratio enclosure,
requires equal integer-part floors at both endpoints at every step,
and reverses endpoints on reciprocation. It certifies all digits
through the first denominator above 2^23, namely 10590737. The
largest digit encountered, including that required successor, is 55.
No approximate logarithm or cached digit table is used.

For each 1<=K<32768, (3) and (10) require
Lambda<K/(3(2^26-1))<log2. Therefore the only possible A is
ceil(K log_2 3). The same rational log bounds certify this integer,
the positive lower bound Lambda_low=A log2_low-K log3_high, and
the safe integer cap floor(K/(3 Lambda_low)) for m. Exactly five
pairs have this cap at least 2^26-1:

| K | A | gcd(K,A) | m cap | l | H cap | p(l) bound |
| --- | --- | --- | --- | --- | --- | --- |
| 14936 | 23673 | 1 | 80497516 | 27 | 41 | 1298 |
| 15601 | 24727 | 1 | 285817586 | 29 | 44 | 3901/2 |
| 29872 | 47346 | 2 | 80497516 | 27 | 41 | 1298 |
| 30537 | 48400 | 1 | 127168690 | 28 | 43 | 1587 |
| 31202 | 49454 | 2 | 285817586 | 29 | 44 | 3901/2 |

For each row, l is chosen by 64*3^(5l)>=243(m_cap+1)^8.
Equation (8) therefore gives 3^l>X. The displayed H cap follows
from 2^(H+1)<=X<3^l. The final column is (H_cap+3)f_l/2,
computed from (4), and is strictly less than K in every row.
Thus (7) excludes all five. The loop checks every K in (16),
including unreduced totals; the table is its complete output.

## Controls, scope and verification record

For 3x-1, the defect in (10) is negative, so the argument does not
exclude its positive cycles through 5 or 17. The 5x+1 cycles through
13 and 17 have different homogeneous multipliers, run coordinates
and logarithmic comparisons. The evidence reconstructs all four.
It also retains the H19 nested carry values and the ordinary
normalized-alias path, neither of which this proof orders or merges.
Arbitrarily long ordinary continuations after a separate cut remain
compatible with (7), which requires a closed primitive source.

The evidence constructs ordinary unclosed W returns with k=17,18,32,
in both endpoint directions. Thus the excluded alphabet is not a
vacuous path restriction. These examples test the literal guards and
height estimate, and do not replace the complete infinite argument.
Rational closure supplies no nonzero ordinary spacing in (7).

The proof is author-recorded. Its new finite checks are exact and
re-runnable. The large continued-fraction certificate and the
all-cycle minimum theorem are consumed at their retained author
standing; no independent review or external period floor is claimed.
Mixtures with shorter suffixes and arbitrary old suffixes remain open.
