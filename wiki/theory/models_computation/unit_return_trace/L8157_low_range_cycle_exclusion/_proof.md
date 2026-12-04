---
name: theory/models_computation/unit_return_trace/L8157_low_range_cycle_exclusion/_proof
title: "Low cyclic range and narrow ordinary height exclude cycles \u2014 proof"
desc: "Exact argument, finite certificates, and scope."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Low cyclic range and narrow ordinary height exclude cycles — proof

***

## Ordinary integer height floor

Run the accelerated odd map (3n+1)/2^v2(3n+1) on each of the 512 positive
odd starts n<1025. The retained algorithm records every edge and checks
that each path reaches 1. There are 834 distinct edges; the maximum odd
value encountered is 83501 and the longest path has 65 edges. A
nonterminal cycle meeting any of these starts would also reach 1, so
its minimum is at least 1025. This uses no open Green-moment assertion.
A one-phase positive integer cycle solves (2^a-3)x=1 and is terminal;
therefore a nonterminal cycle has r>=2.

## Finite approximation range

Put s=log_2(3). A separate 1024-bit rational-series enclosure determines
126 continued-fraction terms through the first denominator greater than
10^60. Every partial quotient relevant to the preceding denominators is
at most 55. Thus

    |rs-A| > 1/(57r), 1<=r<=10^60, A integral.          (1)

Here is the mathematical step from the finite table. Choose consecutive
convergents p_n/q_n, p_(n+1)/q_(n+1), with q_n<=r<q_(n+1).
Their columns form a unimodular basis. Express (A,r) in that basis.
Oppositely signed coefficients make the convergent errors add in absolute
value; the coefficient of the n-th column is then nonzero. Nonnegative
coefficients using the (n+1)-st column have denominator at least q_(n+1),
which is impossible. Two negative coefficients have negative denominator.
The remaining multiple of the n-th column has error at least its error.
Consequently |rs-A|>=|q_n s-p_n|. The exact continued-fraction formula gives

    |q_n s-p_n| = 1/(q_n alpha_(n+1)+q_(n-1))
                > 1/((a_(n+1)+2)q_n) >= 1/(57r).

The interval algorithm checks the next partial quotient as well as all
denominators below the cutoff, so the last denominator band is included.

## All lengths at cyclic width 11/10

[[theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling/_index|The maximum-to-minimum bound gives M<=2^Delta h and the uniform large-r ceiling]].
For Delta<=11/10, inequality (1), epsilon<r/(3h ln(2)),
2^(11/10)<9/4 and 1/(3 ln(2))<1/2 imply

    M < (9*57/8)r^2, r<=10^60.

Let ell be the least integer with 16*3^ell>=9*57*r^2. Then
2*3^ell>M. [[theory/models_computation/unit_return_trace/L8145_phase_height_separation/_index|Integer phase separation makes all r factors of that length distinct]].
[[theory/models_computation/unit_return_trace/L8156_minimum_split_count/_index|The exact minimum-split count bounds the number of possible factors]].
For 19<=r<=10^60, the lengths are ell=9,...,255. The exact certificate checks

    N(9,11/10)<19,
    9*57*N(ell,11/10)^2 < 16*3^(ell-1), 10<=ell<=255.

Minimality of ell therefore gives N(ell,11/10)<r throughout those bands.
The factor-range hypothesis ell<=r is not assumed circularly: N(ell,11/10)
is at least N(ell,1)=ell+1, so the certified inequality itself gives ell<r.
We obtain r<=N(ell,11/10)<r, a contradiction.

For 2<=r<=18 put A0=ceil(rs). The product identity and h>=1025 require

    1 < 2^A/3^r < (3076/3075)^r.

Exact integer powers show 2^A0*3075^r>=3^r*3076^r at every such r.
No integer A>=A0 can satisfy the required inequality.

For r>=10^60 use the ceiling of L8155 with Delta replaced by 11/10:

    ell = ceil(log_3(87*2^(11/10)*r^(143/10))).

Its first band is ell=1804. Set B(ell)=N(ell,11/10) for ell<=1200;
thereafter use the valid block bound 2(ell+1)M(1200)^k M(j),
ell=1200k+j. The certificate checks B(1804)<10^60 and

    B(ell)^143 * 87^10 * 2^11 < 3^(10*(ell-1)),
        1805<=ell<=3004;
    (2*M(1200,11/10))^143 < 3^12000.

Increasing ell by 1200 multiplies B by at most 2*M(1200); the lower
endpoint of its r-band grows by 3^(1200/(143/10)). The last inequality
propagates every checked band indefinitely. Thus B(ell)<r at all remaining
lengths. Again ell+1<=N(ell,11/10)<=B(ell)<r licenses the cyclic range.
This completes Delta>11/10. The 21/20 class is a subset; its separately
retained block certificate starts at r=3600000.

## Conversion from actual ordinary height

Suppose instead log_2(M/h)<=1403/1280=11/10-1/256. Put

    ell* = min{ell>=1: 2*3^ell>M-h}.

For any forward factor of that length, the height identity gives walk
range at most log_2(M/h)+delta, where
delta=ell*log_2(1+1/(3h)). Since log_2(M/h)<=7/4 and h>=1025,
delta<1/256. For ell*<=8 use 8/2050<1/256. Otherwise minimality and
M/h<4 give h>2*3^(ell*-2), and

    delta < ell*/(4*3^(ell*-2)) <= 9/(4*3^7) < 1/256.

Thus all r length-ell* factors are distinct and have range below 11/10.
The height bounds above still apply with M/h in place of 2^Delta, so
ell* is at most the chosen certificate length ell. For d>=1, N(n,d)
is nondecreasing: from final height y above a word's minimum, choose
a=floor(s+y)>=1 so that the new height lies in [0,1). This injectively
extends each word. Hence r<=N(ell*,11/10)<=N(ell,11/10)<r.
This local-factor argument remains valid even if ell*>r, since its range
was bounded directly, rather than by a single traversal's cyclic range.

The finite certificate is implemented by height_floor, minimum_counts and
close_low_range in the shared evidence. Floating diagnostic rates are not
premises. The production-five and minus-sign controls are outside this
positive-three height-floor and logarithmic argument; threshold ten is
outside the dyadic word hypothesis.
