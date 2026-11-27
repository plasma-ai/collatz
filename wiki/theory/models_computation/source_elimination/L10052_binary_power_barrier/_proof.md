---
name: theory/models_computation/source_elimination/L10052_binary_power_barrier/_proof
desc: Constant-floor separation, an all-offset numerical even-cost bound, and its exact clock limitation.
tags: []
sources: []
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T17:30:31Z
---

# theory/models_computation/source_elimination/L10052_binary_power_barrier/_proof

Use 1=O and 0=E with the shortcut affine maps. The two seven-letter maps
are F1(x)=(243x+287)/128 and F2(x)=(243x+251)/128. They both preserve
(-infinity,-3]. The seven nonempty prefix values at -3 are respectively

\[
(-4,-11/2,-11/4,-29/8,-79/16,-221/32,-221/64),
\]

\[
(-4,-11/2,-31/4,-31/8,-85/16,-239/32,-239/64).
\]

Every value is strictly below -1. All affine maps have positive slope,
so the same bound holds from any input <=-3. The initial four O letters
send -10 to -745/16, and their shorter prefixes are also below -1.
Therefore T_w(-10)<-1 at every permitted source prefix, including the
empty prefix. In contrast, E and O each preserve [-1,infinity), so
T_v(-1)>=-1 for every donor word v. This rules out equality of formal
constant terms at all physical clock pairs. It uses no bound on the
initial exponent or intermediate exponent defects.

## Quantitative synchronized separation

For source length t and odd count o put mu=3^o/2^t and write its
formal constant as C/2^t=mu*(-10+B_t). Normalized constant increments
are nonnegative. The initial four O letters contribute 65/81. A
full subsequent block contributes at most 287/243 times the reciprocal
of the accumulated slope. Summing the geometric tail gives

\[
B_t\le\frac{65}{81}+\frac{16}{81}\frac{287}{243-128}
=\frac{12067}{9315}.
\]

The bound also covers internal prefixes, by extending the word and
bounding its nonnegative remaining increments. Every prefix multiplier
mu is at least 1, as follows directly from the seven prefix counts of
each block and the initial O letters. Set gamma=81083/9315>8. Then
C/2^t<=-gamma*mu. At an e=0 visit in the integral decoder the two
leading coefficients agree, so the carry is the difference of formal
constant terms. Consequently

\[
c\ge\gamma\mu-1>7.
\]

Allowing negative exponent excursions does not change this inequality.
For the source family 3^A-10, donor initial constant -1 is the relevant
restriction; a different positive leading coefficient alone does not
escape the floor, while a different constant below -1 can.

## Numerical meetings at equal endpoint clocks

Put Y=3^A with A>=4. Consider a positive power endpoint exponent
m=A+d>=1, and suppose the actual two native trajectories meet at
the same endpoint clock t. Let o,p be their odd counts and set H=t-o,
E=t-p. Write the constant numerators starting at -10 and -1 as C,D.
The source floor gives C<-2^t and the donor floor gives D>=-2^t.
The numerical equality is

\[
(3^o-3^{d+p})Y=D-C>0.
\]

Thus k=o-d-p>=1. Nonnegative affine increments imply C>=-10*3^o.
The fixed-count constant bound of
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_proof|L10050]]
also gives

\[
D\le 3^p(2^E-1)-2^t<3^p2^E.
\]

It follows that

\[
2^E>3^d\bigl(3^k(Y-10)-Y\bigr)
\ge 2\cdot3^d(Y-15).
\]

Since E=H+d+k, division by 2^(d+k) yields

\[
2^H>(3/2)^d\frac{3^k(Y-10)-Y}{2^k}
\ge(3/2)^d(Y-15).
\]

The fraction increases with k>=1 for Y>10, and equals Y-15 at k=1.
Finally,

\[
(3/2)^d(3^A-15)
=2^A(3/2)^m(1-15/3^A)
\ge (11/9)2^A.
\]

The last inequality uses m>=1 and A>=4. Hence 2^H>2^A and H>=A+1.
The argument permits every integer d for which the donor endpoint is
positive, even an offset whose donor price would be too high.

## Why independent clocks must remain available

The same even-cost bound at independent clocks is false. Let the source
original be 719=3^6-10, of rank 320. The positive donor original 31 has
rank 32 and satisfies

\[
T^5(31)=242=3^5-1,\qquad T^{27}(242)=719.
\]

Thus source endpoint clock 0 meets donor endpoint clock 27, or donor
original clock 32, with zero source E letters. The source's next four
actual letters are 1111; it then exits the specified language. The full
donor word is retained in the positive-witness asset and replayed.
This is a separate small positive calibration, not an infinite language
survivor or a replacement for either original in L10051.

The formal-floor claim is compatible with this witness: a numerical
equality of two unequal affine functions at one source does not require
their constant terms to agree. The theorem neither proves the existence
of a positive infinite survivor nor excludes every possible numerical
meeting after sufficiently many even steps.
