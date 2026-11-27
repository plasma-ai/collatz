---
name: theory/g0_cycles/L2916_full_fold_language_consumer/_proof
desc: "Full decorated transfer bounds, ordinary endpoint spacing, an exact continued-fraction remainder and a conditional logarithm consumer."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2916_full_fold_language_consumer/_proof

Use the elementary fold, rank rotation and width estimates of
[[theory/g0_cycles/L2914_unguarded_integral_return_fold/_index|L2914]].
The proof below does not consume that claim's source-dependent
logarithm or period inputs.

## Statement

Assume the ordinary positive primitive P/R/V cycle in L2914. Use its expanded
period n, down count c, physical minimum m, transformed width Delta, and
complete six-row cyclic word. Let p(l) count its distinct complete length-l
contexts, including every signed carry. Then, for every positive integer l,

    p(l) < 26 (l+7) 25000^(l/22).                         (1)

Consequently, for every integer t>=1,

    n > 26 (22t+7) 25000^t
       ==> Delta >= 3^(53t),  m > (27/2) 3^(53t).        (2)

An explicit, deliberately loose consequence is

    n >= 25000^50  ==>  m > n^(11/2).                   (3)

All three statements are unconditional consequences of L2914's elementary
structural fold. They do not use L328 or the published period floor.

## The complete grammar, without deletion of fold decorations

L2914 proves that the ordinary transformed vertices have successor rank
rotation j -> j+c mod n. Its binary up/down word is mechanical, with

    9/22 < gamma=c/n < 1/2.

Thus down symbols are isolated and every intervening up gap has length one
or two. A binary word of length L has at most L+1 contexts; each has at least
floor(gamma L) down symbols. These facts hold also for windows crossing the
cyclic seam or longer than one period.

The full word is tiled by P,R,AB,DB,AEB. At a down row set f=0 for R and f=1
for D or E. The exact gap transfer matrices, with initial and terminal flags
as row and column indices, are

    M1 = [[1,2],[1,1]],   M2 = [[2,3],[1,2]].

An edge specifies the up letters in that gap and the type of its terminal
down row. The initial down type need not be specified if that row is outside
the context being counted. In particular, this transfer count retains the
choices that replace RP by DB and the AEB tiles; it does not reuse the old
four-row bound.

For v=(3,2)^T one has the entrywise inequalities

    M1 v = (7,5)^T <= (5/2) v,
    M2 v = (12,7)^T <= 4v.                              (4)

For any ordered product A with a one-up and b two-up gaps, positivity gives

    A v <= (5/2)^a 4^b v.

Since (1,1)^T <= v/2, the sum of all entries of A is at most

    (5/2) (5/2)^a 4^b.                                 (5)

There is no commutativity assumption about M1 and M2.

## Endpoint accounting for an arbitrary complete context

Fix a length-l window, occupying positions i,...,j=i+l-1. Let d be the last
down position strictly before i, and e the first down position strictly
after j. Successive down positions are separated by two or three rows, so

    1 <= i-d <= 3,   1 <= e-j <= 3,
    l+1 <= L=e-d <= l+5.                               (6)

The binary window from i-3 to j+3 has length l+6. It determines d,e and
every complete up-gap length between them. Since the initial down at d and
the terminal down at e are both outside the original window, every full
context is the restriction of an edge path through the corresponding
matrix product. No unsupplied initial D/E choice is needed. Summing all
matrix entries therefore bounds its full decorations.

There are at most l+7 possible length-(l+6) binary windows. For any one of
them let r be the number of down rows in positions d,...,e-1. If a,b count
the one-up and two-up gaps then

    a+b=r,  2a+3b=L,
    a=3r-L, b=L-2r.

Mechanical balance gives r>9L/22-1. Therefore

    (5/2)^a 4^b
      = 25000^(L/22) (125/128)^(r-9L/22)
      < (128/125) 25000^(L/22).                        (7)

Here 25000=2^3*5^5; the identity is exact. Combining (5)-(7), and using
L<=l+5, gives fewer than

    (64/25) 25000^((l+5)/22)

complete decorations for each extended binary window. The exact comparison
25000^5<10^22 gives 25000^(5/22)<10. Thus the coefficient is less than
128/5=25.6<26, proving (1).

This is an upper bound on realizable complete contexts. Its proof safely
overcounts abstract decorations. The fact that the abstract language has
exponentially many words is compatible with this bound and is not used to
assert existence of any ordinary cycle.

## Ordinary integer spacing and the explicit tail

Two equal complete length-l contexts have the same affine row, with
numerator multiplier 3^J and denominator a power of two. Subtracting the
equations for their two distinct ordinary starting vertices shows that
their terminal difference is a nonzero integer divisible by 3^J. Rank
rotation and primitivity make the terminal vertices distinct. Since

    J >= 2l + floor(9l/22),

putting l=22t gives Delta>=3^(53t). Pigeonhole and (1) give the hypothesis
in (2). L2914's unconditional Delta<2m/27 supplies its minimum bound.

For (3), define B_t=26(22t+7)25000^t and choose the largest nonnegative
integer t such that B_t<n. If n>=25000^50 then t>=48, because

    B_48 = 27638*25000^48 < 25000^50.

Also n<=B_(t+1). The exact integer comparison

    3^106 > 128*25000^11                                (8)

and (2) give

    m^2 > (729/4)128^t 25000^(11t).

It suffices to prove

    (729/4)128^t > [26(22t+29)25000]^11.               (9)

At t=48, 128^48=2^336, whereas
26*1085*25000=705250000<2^30, so the right side is less than 2^330.
The quotient of the left side by the right side grows at each step:

    128*((22t+29)/(22t+51))^11
       > 128*(2/3)^11 > 1,

using 2^18>3^11. Thus (9) holds for every t>=48. It follows that
m^2>n^11, proving (3).

The more precise critical exponent of (1)-(2) is

    beta0 = 53 log(3) / log(25000).

For every beta<beta0, (2) yields an effectively computable threshold beyond
which m>n^beta. The elementary exponent 11/2 was chosen to make both the
threshold and its proof short, not because it is sharp.

## Why the first geometric repair does not improve the language

Every new folded auxiliary input is at most Q=3(z+1)/4. Every old auxiliary
input is at least 3z/4+29/8, so the two types are geometrically separated.
But the strongest resulting rank assertion is already in the grammar.

The original maximum z is an R input, hence z=27 mod32, and its fold Q is
an ordinary vertex divisible by three. Every transformed down output is at
most Q: D/E outputs are folded vertices and retained R outputs are at most
R(T)=Q-1/16, where T=(8z+5)/9. Every transformed up output exceeds Q.
For P and A this follows from the original lower bound a>=2z/3+8/3;
old B outputs are still larger. A new B output equals R(w) for a high
integer R input w>T, so it is greater than Q-1/16 and is two modulo three;
it therefore cannot equal the integer Q. Hence Q is exactly the greatest
down output, at rank c-1. New auxiliary vertices are below the rank cut c,
old auxiliary vertices above it. This is precisely the distinction
between an auxiliary vertex entered from a down row and one entered from
an up row under the rank rotation. It removes no transfer-matrix edge.

Thus the proposed geometry-only repair does not establish a smaller
decoration entropy. The successful repair is to count the entire larger
language and retain its weaker, but uniform, arithmetic consequence.

## Exact exclusion of the intermediate band

Write Q_t=26(22t+7)25000^t and N0=25000^50. Suppose
36000000<n<=N0, and choose the greatest t with Q_t<n.
Since Q_1=18850000, one has t>=1 and n<=Q_(t+1).
The exact integer inequalities

    54*3^53 > 25*Q_2^2,
    3^53 > 25000^2*(73/51)^2

prove by induction that

    m > (27/2)3^(53t) > (25/4)Q_(t+1)^2 >= (25/4)n^2.

Indeed Q_(t+2)/Q_(t+1)<=25000*(73/51) for t>=1.
The physical totals are K=2n+c and A=3n+2c. Their coefficient
matrix has determinant one, so gcd(A,K)=gcd(n,c)=1. Also
K<5n/2 and log2>2/3. Positive unit forcing gives

    0 < Lambda=A log2-K log3
      =sum_i log(1+1/(3x_i)) < K/(3m).

Therefore

    0 < A/K-log_2(3) < 1/(3m log2) < 1/(2K^2).

Legendre's continued-fraction criterion makes A/K an upper regular
convergent of log_2(3). This elementary criterion concerns reduced
fractions and strict error less than 1/(2K^2); no effective
transcendence estimate is involved.

The following retained exact computation excludes every such
convergent with K<5N0/2. It avoids floating point entirely. For
B=2 or 3 use

    log((B+1)/(B-1)) = 2 sum_(j>=0) 1/((2j+1)B^(2j+1)).

Set S=2^4096 and R=2080. A lower numerator is

    lo_B=2 sum_(0<=j<R) floor(S/((2j+1)B^(2j+1))).

An upper numerator is

    hi_B=lo_B+2R+
      ceil(2S B^2/((2R+1)(B^2-1)B^(2R+1))).

The last term bounds the positive geometric tail; each of the R
rounding errors contributes less than 2/S. B=3 bounds log2 and
B=2 bounds log3. In the notation lo2,hi2,lo3,hi3 for these
logarithms, the ratio lies between lo3/hi2 and hi3/lo2.

Apply the continued-fraction algorithm simultaneously to the two
rational endpoints. Every accepted digit has identical lower and
upper floors. Reciprocal steps reverse the endpoint order. The
retained checker fixes 423 digits, stopping only after a convergent
has denominator greater than 5N0/2; increasing denominators give
coverage of all candidates. Each convergent is certified as upper
or lower using the same logarithm intervals.

For every upper convergent with n=2K-A>36000000 and
9n<22c<11n, where c=2A-3K, choose t as above. The checker
finds 203 such candidates in its denominator range and verifies

    (A lo2-K hi3)*81*3^(53t) > 2K S.                 (12)

This contradicts Lambda<2K/(81*3^(53t)), which follows from
the ordinary spacing bound. The smallest certified integer lower
bound on the ratio in (12) is 5129. The first candidate is
(A,K,n,c)=(272500658,171928773,71356888,29214997), with t=1.
Any extra candidate whose derived n exceeds N0 is harmlessly
checked too. The [executable evidence](evidence/_index.md) regenerates
all interval endpoints, digits and candidates from these exact inputs;
no stored numerical success is a premise. This proves the band exclusion.

## A conditional analytic consumer and its exact missing input

Suppose there is a positive real H0 such that, for all positive
integers A,K with A>=H0,

    abs(A log2-K log3) >= A^(-17/4).                  (13)

This is an explicit additional premise, not a conclusion of the
finite calculation. For the positive source above, (13) and unit
forcing imply

    m < K A^(17/4)/3
      < (5/6)4^(17/4)n^(21/4) < 512 n^(21/4),

using K<5n/2 and A<4n. For n>=N0, one has n^(1/4)>512,
contradicting m>n^(11/2). Since A>3n, this proves

    n < max(N0,H0/3).

The analytic constant 512 can be checked without logarithmic
rounding: 4^(17/4)=256 sqrt(2)<256*(3/2), so the preceding
coefficient is less than 320. A deliberately loose 512 simplifies
the tail comparison.

No verified estimate (13) with a numerical H0 is supplied here.
An outside theorem saying that its threshold is effectively computable
would still require that threshold to be supplied or reconstructed
before an executable finite remainder is available.

For n<=36000000, the number of folded vertices is at most c<n/2,
so L2914's separately qualified bounded-fold exclusion applies.
It uses L328's claims-checked, proof-unverified logarithm premise
and Hercher's separately stated all-m period floor with computational
inputs unverified. Retaining exactly those qualifications, and adding
(13), leaves only

    N0 < n < H0/3.                                   (14)

If H0<=3N0 this interval is empty. Otherwise a further exact
continued-fraction calculation over (14), or another finite exclusion,
is required; the existence of a finite interval alone excludes nothing.

## Controls and scope

The language bound safely overcounts abstract decorations. The ordinary
application uses rank rotation on one integer cycle and a nonzero
integer terminal difference divisible by 3^J. The two rational
P/R/V controls obey the grammar but do not provide this integer
spacing. The ordinary PR, PPR and VR tests are literal unclosed
paths; no positive cycle is manufactured from them.

For 3x-1 the positive unit logarithm defect has the opposite sign.
For 5x+1 the multiplier and all physical return rows change. The
four ordinary comparison-map cycles are reconstructed by the evidence;
none is excluded by this argument. The full six-row bound removes
one restricted language obstacle but supplies neither all-return
coverage nor a proof of L526.
