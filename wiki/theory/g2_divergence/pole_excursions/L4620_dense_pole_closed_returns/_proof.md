---
name: theory/g2_divergence/pole_excursions/L4620_dense_pole_closed_returns/_proof
title: "Finite dense-pole returns and a complete periodic depth control — argument"
desc: "Exact argument, original guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T08:24:35Z"
updated: 2026-10-31T21:28:12Z
---

# Finite dense-pole returns and a complete periodic depth control — argument

***

Write phi(x)=(49x+1)/64 and use T, P, K and full depth D as in L4617.
This is a distinct initial phase. Its slope divided by 17/32 is not a power
of three, so a synchronous identity excursion from that class cannot
silently install it. The original guard is n=47 modulo 64, and then
0<m=phi(n)<n.

## Integral state arithmetic

For any integer d, write

    y=(49*3^max(d,0)*x+B)/(64*3^max(-d,0)).

Let k=max(-d,0), e=B mod 2, d'=d+f-e and k'=max(-d',0). Then

    B'=(3^(f+k'-k)*B+64*f*3^k'-49*e*3^max(d',0))/2.

This follows by coefficient comparison; the exponent f+k'-k is nonnegative.
The binary parity of B forces the input bit e. The output bit f is the
actual bit for an ordinary history; choosing it constructs a finite word,
not a free choice on an already fixed orbit.
Starting at (d,B)=(0,1), the burst pair (11110)^r/1^(5r) ends at

    d=r,                 B=65*3^r-64.

Indeed T_11110(x)=(81x+65)/32, with pole-65/49.

Choose output zero until d=0. For d>0 the recurrence is

    e=B mod 2,       B'=(B-49*e*3^(d-e))/2,       d'=d-e.

As long as d' remains positive, B' stays a nonzero ternary unit. Thus any
consecutive even input steps end: they halve a nonzero integer until it is
odd. Exactly r input odd steps clear d, in a finite time N(r). This proves
termination, not a bound on N(r)/r.

## Finite complete return certificate

At d=0, use the retained 4096-row table indexed by B modulo 4096. Each row
has paired words of length 12 and equal odd count O<=7, with

    B'=(3^O*B+C)/4096,          |C|<=4115941,
    C=64*C_output-49*C_input.

Whole-word coefficient identities, divisibility, and every ordinary binary
step are checked for every row. If B is replaced by B+4096h, its endpoint
changes by 3^O*h; each intermediate division and parity remains valid by
induction. No extra odd-prime division is being imposed on an arbitrary
integer source: literal paired histories provide their integral states.

Put R=2157. Exactly

    2187*2157+4115941=8833300 < 8835072=4096*2157.

Hence [-R,R] is invariant, and |B| strictly decreases outside it. For each
of its4315 integers, the retained core table specifies a return to B=1,
with equal word weights and length at most 74. These are verified individually,
not inferred from a graph search cutoff. Input runs have length at most 10,
output runs at most 11; each nonempty core input ends in zero. The four
explicit escape words for 277,341,405,1295 are retained with the certificate.
This proves every integral carry has a finite return, and therefore proves
finite closure of the stated U_r,V_r algorithm for every r.

For clarity, a row from B to B' is checked without trusting the state search.
If its input/output carries are C_u,C_v and length and weight are L,O,

    64*C_v-49*C_u=2^L*B'-3^O*B.

Choose terminal x congruent to -B'/49 modulo 64. The inverse affine formula
then fixes an initial residue modulo 2^(L+6), and a sufficiently large
positive lift gives positive n and m=(49n+B)/64<n. The congruences give the
literal input/output words, which the checker also follows step by step.
For a closed concatenation B=B'=1, this is always the same original
m=phi(n). Each entire finite history fixes n,m; different finite histories
may require different lifts.

## Full input envelope independent of return speed

For any concatenation with each r>=60, the initial (11110)^r has runs of
four. Normalization has exactly r input ones in total and starts at offset5r.
A run crossing from it into policy or core has length at most r+10 and
score at most 3r+30-10r<12 from the block boundary. The certificate bounds
policy runs by 7, policy joins by 14, policy/core joins by 17, and a core/next
burst join by 14. An empty core can join normalization to the next four
ones, already covered by r+10. All other tail runs have score at most
51-10r<12 from their own boundary, and earlier boundaries only discount
them further. The first four input ones attain12. Thus D_input=12 at every
block boundary, including the whole infinite future, without a length bound
on normalization or closure.

## An expanding return and the periodic depth control

A short exact closed pair is

    input =1111011110101100010,
    output=1111101111100110000.

It has length 19, weight 12 and multiplier531441/524288>1. Its carry identity
is 64*C_output-49*C_input=2^19-3^12.
The retained r=256 pair has length 1803, weight 1287, normalization length 513,
and closing length 10. It starts with input(11110)^256 and output1^1280 0.
Every prefix multiplier on both words is at least one and the common
period multiplier M=3^1287/2^1803 exceeds one.

Repeat this word pair forever. Each period contributes a fixed finite
inverse-prefix sum times M^(-k), so both complete sums converge and both
all-time multipliers diverge. Full depth is periodic. Reading three periods
backwards computes every phase exactly: a later occurrence of the same
phase loses2L in its score, and each word has a zero, so every crossing
run is already represented. Exact values are

    D_input(0)=12,
    min_phase D_output=1695,
    max_phase D_output=3858.

Thus real completion and recurrent fixed phase do not force an exit at the
particular threshold1440. The periodic output is H2 at a larger bound;
it is not H1. The unique infinite literal sources are

    x*=-C_input/(3^O-2^L),
    y*=-C_output/(3^O-2^L)=phi(x*).

Both are negative rationals. Positive real prescribed branch histories also
have finite positive completions when started at x0>0, y0=phi(x0)>0.
Neither those real histories nor arbitrarily long positive integer lifts
produce one infinite positive integer source.

## Original cost and cousin checks

At every actual return on the same original pair, weights balance and

    K_m(t)=(49/64)*K_n(t)+1/(4*P_n(t)).

If n is a completion-minimum divergent H2 source on the actual original
guard, L8390 gives P_n>=1 and L3924 gives kappa(n)>=n+1>=48. Therefore
K_m(t)<=37*kappa(n)/48. This pays any offered cofinal returns; it supplies
neither acquisition nor their occurrence nor output H2.

For the unchanged19-step pair, the affine endpoint residual is 0 for 3x+1,
7153/16777216 for 3x-1, and 701827355/16777216 for 5x+1.
More generally changing the sign of the injection in a ternary closed pair
changes its residual to2*(M-1)/64. Changing3 to5 sends11110 to
(625x+203)/32, with pole-203/593, not-65/49. Related cousin transport
constructions are not excluded; the specified identities fail at these
explicit coefficients.
