---
name: theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/_refutation
desc: "Complete affine heads and two compatible congruences license a finite positive-integer counterexample with symbolic exponent."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/_refutation

***

Write A=110, B=101, U=A^3 B^3. Its length/count/carry are

    |U|=18, O(U)=12, C_U=1568693.

The negative rational basepoint that U sends to -5 is

    n_*=-2879413/531441,       531441=3^12.

This rational is a construction device, not the original source. Under the
first shadow its image is -2712757/531441. The literal rational parity word

    V=1101101110000111101

has length 19, count 12, carry 2712757 and sends this image to zero. The
odd-denominator parity and the affine formula are both checked directly.

Now fix, once and for all,

    r = 3282389433377550124038783591,
    N = 18+3r = 9847168300132650372116350791,
    q = 110,       J=27,
    n = (110*2^N-2879413)/531441,
    m = (n-15)/4.

The exponent specifies one ordinary positive integer, although writing all
its binary digits is unnecessary. It is not a 2-adic or a horizon-dependent
source in this counterexample. The complete source conductors are

    110*2^N = 2879413                 (mod 3^12),
    110*9^r = -2                     (mod 8^27).

Both are verified by modular exponentiation. For reproducibility, r is the
simultaneous solution

    r=82437                         (mod 118098),
    r=4717396380086064677479         (mod 2^77).

The moduli share exactly 2 and the parities agree. No ternary digits or
primitive content have been dropped. The resulting integer n is 507 mod 512,
so m and all four original shadows are positive integers smaller than n.

The input follows U A^r B^27. Indeed

    T^18(n)=110*8^r-5,
    T^N(n)=110*9^r-5,
    T^(N+81)(n)=9^27*(110*9^r+2)/8^27-7.

The first congruence supplies the original integer and U, the middle pure-A
string is licensed by its displayed multiple of 8^r, and the second
congruence supplies every bit of B^27. These statements can also be verified
with the unique parity residue of each complete affine word. All states
are those of this one positive integer. Since the word starts with A^3,
every original prefix clock is at least one: thereafter the smallest
within-block factor is (3/4)(9/8)^3>1. Positive carries therefore exclude
first descent throughout the certified prefix.

The donor's complete actual head is V followed by N-21 even steps:

    T^19(m)=110*2^(N-21),
    T^(N-2)(m)=110,
    3^12*m+2712757=110*2^(N-2).

It has length N-2 and exactly twelve odd steps. The small orbit of 110 is
replayed to 1. At its time 81 its endpoint is 2 and its odd count is 46,
so

    L_81(110)=2^82/3^46>442>4*110.

Consequently, at t=N+79, which is inside the certified original prefix,

    L_t(m)=(2^(N-2)/3^12)*L_81(110) > n+7.

For the last strict inequality, multiply by 3^12 and use

    3^12*(n+7)=110*2^N+840674,
    2^(N-2)*(L_81(110)-440) > 2^19*2 > 840674.

At a block endpoint 3h the input completion is
n+sum_(j<h)(D_j/9)*(8/9)^j, with D_j in {5,7}. It is at most n+7, and
monotonicity gives the same bound at t, since the next complete block is
still certified. Thus this also refutes comparing these two actual prefix
completions at this time. In fact m converges, so its completion eventually
exceeds every finite budget.

The source form 531441*n+2879413 is primitive. Its exact valuation is N+1
and its size is 55*2^(N+1); it pays, rather than beats, its complete dyadic
price. The donor form 531441*m+2712757 is primitive too. Its incoming clock
is 3^12/2^(N-2). The original clock at time N is
3^(12+2r)/2^N, with complete carry

    C_(U A^r)=2879413*9^r-5*2^N.

No equality of these endpoints or clocks is assumed, and there is no JOIN
claim. This is a fully guarded finite-prefix counterexample, not a constructed
infinite coded orbit or a minimizing divergent source. Varying the congruence
solutions gives more finite sources; it would not stabilize the original.

The executable verifier retains the symbolic source as a mathematical
witness and checks its modular conditions directly. The unique parity class
of a binary word follows by induction from its affine equation modulo 2^M;
each odd multiplier is invertible modulo two. In particular the displayed
full-word equations license every prefix, not only the final endpoint.

For the donor, N>=21 and the equation after V imply that its source has
V's unique residue modulo 2^19; positivity follows from m>0 and the
positive map. The subsequent N-21 divisions are literal because q=110 is
even. All input and donor states used in the refutation are therefore those
of the same two ordinary positive integers. Negative rationals merely help
derive their exact source equations.

The three sources (n-15)/4, (3n-41)/8 and (9n-115)/16 are successive
actual iterates for n=507 modulo 512. They all converge in this example.
The remaining affine source (11n-57)/16 has a different rational-basepoint
head ending at 1 rather than zero; no failure for it is asserted.
