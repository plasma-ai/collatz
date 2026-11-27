---
name: theory/g0_cycles/L2432_short_w_return_frequency/_proof
desc: "A weighted renewal count retains both context boundaries; sliding-window selection and exact period reductions give a positive short-return frequency."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2432_short_w_return_frequency/_proof

Assume the cycle in the [statement](_index.md) satisfies 2048 S<=K.
All phases, contexts and endpoints below belong to this one primitive
ordinary odd cycle. Let m and X be its minimum and maximum, and A its
total exponent. Write T for the odd map to distinguish it from the count S.

## Complete gaps and physical contexts

Mark every exponent k>1 in the physical exponent word. If consecutive
marks are separated by s positions, the corresponding return has s=r+2.
Call its starting mark short if s<26. The
[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_index|run coordinates
and height estimate proved in L2431]] apply to every W return, without
the long-suffix hypothesis. With q=k-1 they give

    (s-1)alpha<q<s alpha+1,  alpha=log_2(3/2),
    64 X^5<243(m+1)^8,
    X<2^(13/5)m^(8/5),  H+3<=log_2 X+2.              (1)

There are at most two q values for a fixed visible s. Every k in the
cycle is at most H+3. Consecutive marks have distance at least two.

In a length-l context with at least one mark, let d be the distance
from its first mark to its last. The d positions between them decompose
uniquely into complete gaps s>=2. Each complete gap permits at most two
labels on its starting mark. The final mark has at most H+3 choices,
regardless of its following gap. The first mark can occupy l-d positions;
those choices specify both the initial and final strings of ones. Thus
no boundary label or partial run has been discarded.

For a positive weight z<1 on each completed short gap, put

    w_0=1,
    w_d=sum_(s=2)^d 2 z^[s<26] w_(d-s)  (d>=1).

Here brackets denote an indicator. An upper bound for the sum of the
weights of all complete exponent contexts is

    P_z(l,H)=1+(H+3) sum_(d=0)^(l-1) (l-d) w_d.       (2)

The first term is the all-one context. Different constructions that
produce the same word only overcount it. The bound includes contexts
crossing the cyclic seam and contexts longer than K.

## A weighted selection of many windows

Put rho=28/25 and define

    G_long=2 rho^(-26)/(1-rho^(-1)),
    G_short=2 sum_(s=2)^25 rho^(-s),
    z=(1-G_long)/G_short
      =838066069311765587267561149014259
       /594016615120792794794336248003141875.

The exact comparisons in the [evidence](evidence/_index.md) give
0<z<1 and G_long+z G_short=1. Induction in the positive recurrence
therefore gives w_d<=rho^d for every d. Since

    sum_(t>=1) t rho^(-t)=rho/(rho-1)^2=700/9,

equation (2) yields P_z(l,H)<80(H+3)rho^l.

Count short starting marks with multiplicity in each of the K length-l
windows. Their total is exactly l S, even if l>K. Since S<=K/2048,
at least K/2 windows have at most l/1024 short starts. Call these good.
Every completed short gap in a good window starts inside it, so its
number is also at most l/1024. Its weight is consequently at least
z^(l/1024). The number p_good(l) of distinct good physical contexts obeys

    p_good(l)<80(H+3) eta^l,  eta=rho z^(-1/1024).     (3)

This is a selection by a global average, not an assertion that every
window has small short-gap frequency. The exact integer comparisons

    (rho^1024/z)^1000 < 3^(109*1024),
    rho^1024/z < (5/4)^1024

give eta<3^(109/1000) and eta<5/4.

Two equal complete physical contexts give
2^E(y-y')=3^l(x-x'). Distinct phases in a primitive ordinary cycle
have distinct terminal integers. Hence 3^l divides a nonzero difference
of terminal states. For l=floor(log_3 X)+1 this is impossible. By (3),
it suffices to prove

    200(H+3) X^(109/1000)<K.                         (4)

Indeed p_good(l)<100(H+3)X^(109/1000)<K/2, while at least K/2
starting phases are good. This is the ordinary-source spacing step.

## The two weighted period reductions

The positive forcing identity and
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]] give

    0<Lambda=A log2-K log3<K/(3m),
    m<(2^18433/3)K^(17/3).

Together with (1) these imply

    X<2^29496 K^(136/15),
    H+3<30000+10 log_2 K.                            (5)

In a bin 2^d<=K<2^(d+1), a sufficient condition for (4), after
raising it to power 15000, is

    [200(30000+10(d+1))]^15000 2^(1635*29496)
      <2^(176d).                                    (6)

At d=327680 the bracket is less than 2^30 and
30*15000+1635*29496<176d. The ratio of consecutive linear
brackets decreases with d; its 15000th power is less than 2^176
at this initial d. Thus (6) holds for every d>=327680, excluding
K>=2^327680.

For K<2^327680 the
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|large finite
continued-fraction certificate]] covers all reduced denominators
of A/K and their successor digits: its cap is (5/2)2^327680 and
its digits are less than 2^32. The elementary convergent lower bound
and Legendre's contrapositive, as in L2431, imply

    m<2^32 K^2,
    X<2^54 K^(16/5),  H+3<60+4 log_2 K.              (7)

No coprimality of A and K is assumed. Substitution in (4), with
power 5000, gives the sufficient bin inequality

    [200(60+4(d+1))]^5000 2^(545*54)<2^(3256d).        (8)

It holds at d=40 and propagates by the decreasing ratio of consecutive
linear brackets. This excludes K>=2^40. Therefore K<2^40, and (7)
gives X<2^182<3^128. The chosen length l is at most 128.

## Windows containing no short start

At most l S windows contain a short starting mark, by counting incidences.
Since l<=128 and S<=K/2048, at least 15K/16 windows contain none.
All complete gaps visible in one of these windows have length at least 26.
The zero-short complete-context count in L2431 therefore applies:

    p_0(l)<=(H+3)f_l/2,
    f_0=1, f_l=1+2l (1<=l<26),
    f_l=f_(l-1)+2f_(l-26) (l>=26),
    p_0(l)<4(H+3)X^(3/29).                          (9)

The last mark still carries its entire k label. The property that its
outgoing gap is long is not required to identify it. A sufficient
condition for repetition among the 15K/16 selected windows is

    5(H+3)X^(3/29)<K,                               (10)

because 4/5<15/16. The same 145th-power bin comparisons as in
L2431, with 5 instead of 4, give

    [5(a+b(d+1))]^145 2^(15C)<2^(97d).

For (C,a,b)=(54,60,4) the comparison holds from d=24 and propagates
by its decreasing bracket ratio. Using (7), this excludes K>=2^24.
A short continued-fraction certificate then covers q<2^24 with
successor digits at most 55; its first denominator above the cap is
53715833. The convergent bounds yield

    m<32K^2, X<2^11 K^(16/5), H+3<16+4 log_2 K.

For (C,a,b)=(11,16,4) the same comparison holds from d=15. Thus

    K<32768.                                        (11)

## Every remaining period

If K<2048, the assumed inequality 2048S<=K forces S=0.
L2431 excludes the whole cycle in this case.

For each 2048<=K<32768 use positive rational atanh series bounds
for log2 and log3, with 180 terms as in L2431. They certify
A_0=ceil(K log_2 3) and a positive rational

    lambda_low=A_0 log2_low-K log3_high.

Every possible A is at least A_0. Hence, without requiring A=A_0,

    m< K/(3 lambda_low),
    M=floor(K/(3 lambda_low))

is a safe upper bound for the integer minimum. Choose l with
64*3^(5l)>=243(M+1)^8 and put
H_cap=(3^l-1).bit_length()-2. Equation (1) gives X<3^l and
H<=H_cap. At most floor(K/2048)l windows contain a short start.
The exact check over every K in this range proves

    (H_cap+3)f_l/2 < K-floor(K/2048)l.                (12)

The largest ratio of the left side to the right side is 301/912,
at K=2301: A_0=3647, M=860563, l=21, H_cap=32,
and the two sides are 1505/2 and 2280. The largest minimum cap is
285817586, attained at K=15601 and K=31202. The inequality (12)
therefore supplies repeated zero-short contexts for every period in (11),
contradicting ordinary spacing. This proves 2048S>K.

## Controls and verification record

The sign-sensitive step is Lambda>0 from positive additive forcing;
it reverses for 3x-1. The multiplier five changes the run-label and
height relations as well as the endpoint divisor. Their cycles through
5 and 17, and through 13 and 17 respectively, are retained by the
evidence. None of the combinatorial counts alone excludes those maps.

The endpoint argument requires a closed primitive ordinary source;
rational closure does not provide nonzero integer spacing. The t>=1
input to (1) is also ordinary integrality. No normalized vertices are
identified, no nested intervals are ordered, and arbitrary finite
post-cut continuations remain compatible with the argument. The nesting
and alias controls of L2431 are retained.

The proof and new exact computations have author standing. L2921 and
L2920's large certificate remain held premises; the evidence does not
rerun or independently verify them. The conclusion is a frequency
constraint within the full W family. Neither frequent-short W cycles
nor arbitrary old suffixes are excluded.
