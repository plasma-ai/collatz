---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/overlap_selector
title: A binary period selects a factor outside the common period
desc: |
  A binary channel against an arbitrary periodic background gives an
  original prime-power deficit after their common period is removed.
  An exact denominator-order identity handles overlapping periods and
  bounds the cost of nonsmooth channel amplitudes. Equal-period
  cancellation remains a real obstruction.
tags: []
sources: []
created: 2026-10-20T20:47:23Z
updated: 2026-10-20T20:47:23Z
---

# A binary period selects a factor outside the common period

**Standing and target.** Author-recorded proofs by Plasma AI. This
replaces the coprime-period hypothesis of the
[complementary selector](complement_selector.md) by a condition on the
actual binary period. The background may have arbitrary integer
coefficients. It does not extract such a channel from every word in
the [original integral domain](_index.md).

## Binary digits recover the multiplicative order

Let \(X,Y\ge2\) be coprime integers, \(X\ne Y\), let \(m\ge1\)
be an integer, and put

\[
 D_j=X^j-Y^j,\qquad
 T=\sum_{j<m}\epsilon_jX^jY^{m-1-j},\qquad
 \epsilon_j\in\{0,1\}.
\]

For a divisor \(h\mid m\), put \(B=D_m/D_h>0\). Then

\[
 B\mid T\quad\Longleftrightarrow\quad
 \epsilon_{j+h}=\epsilon_j\text{ for every }j\pmod m.       \tag{1}
\]

The backward direction is the geometric-sum identity. For the forward
direction, let \(T_h\) be the homogeneous sum of the cyclically shifted
digits \(\epsilon_{j+h}\). Reduction modulo \(D_m\) gives

\[
 X^hT_h\equiv Y^hT\pmod {D_m}.
\]

The assumption \(D_m\mid D_hT\), and the fact that \(X\) is a unit
modulo \(D_m\), imply \(D_m\mid T_h-T\). The difference coefficients
belong to \(\{-1,0,1\}\) and sum to zero. If they are nonzero they
include both signs, so

\[
 |T_h-T|<\sum_{j<m}X^jY^{m-1-j}
       =\frac{|D_m|}{|X-Y|}\le |D_m|.
\]

Hence \(T_h=T\). A nonzero polynomial with coefficients in
\(\{-1,0,1\}\) cannot vanish at \(X/Y\): after removing its zero
constant terms, the rational-root theorem would make \(X\ge2\)
divide a constant coefficient equal to \(1\) or \(-1\).
Thus all difference coefficients vanish, proving (1).

There is an equivalent exact order statement. Define

\[
 q=\frac{|D_m|}{\gcd(|D_m|,T)},
\]

and let \(r\mid m\) be the least period of the binary sequence,
with constant sequences assigned period 1. Then

\[
                  \operatorname{ord}_q(X/Y)=r.            \tag{2}
\]

Here the order modulo 1 is defined to be 1. The periodic geometric
sum gives \(q\mid |D_r|\), so the order divides \(r\). Conversely,
if the order is \(h\mid m\), then \(q\mid |D_h|\), hence

\[
 D_m\mid D_hT,\qquad (D_m/D_h)\mid T.
\]

Equation (1) makes \(h\) a period, giving equality in (2).
This is an identity for the reduced denominator of the actual digit
sum, not an assumption that a generic conductor prime has full order.

## A periodic background and the entire conductor

Now put \(X=2^a,Y=3^k\), with integers \(a,k,m,n\ge1\).
Suppose a positive
word has \(d=\operatorname{lcm}(m,n)\) blocks of common length \(k\)
and sum \(a\), and its **actual block numerators** are

\[
 C_j=\alpha\epsilon_{j\bmod m}+V_{j\bmod n},              \tag{3}
\]

where \(\alpha\ne0\) is an integer, the digits are binary, and
the \(V_i\) are arbitrary integers. Legality of the blocks is a
hypothesis; the decomposition concerns their numerators, not formal
coefficients substituted for an actual word.

Set \(h=\gcd(m,n)\) and

\[
 B_m=D_m/D_h,\quad B_n=D_n/D_h,\quad
 H=\frac{D_dD_h}{D_mD_n},\quad
 V=\sum_{j<n}V_jX^jY^{n-1-j}.
\]

All three displayed factors are positive integers, and
\(\gcd(B_m,B_n)=1\). The Euclidean algorithm for the coprime
bases gives \(\gcd(|D_m|,|D_n|)=|D_h|\); their least common
multiple divides \(|D_d|\), which also proves integrality of \(H\).
Exact grouping of the original numerator gives

\[
 D:=|\Delta|=|D_h|HB_mB_n,\qquad
 \rho=HZ,\qquad Z=\alpha T B_n+VB_m.                      \tag{4}
\]

No assumption that these factors are all pairwise coprime is made.
Only \(B_m,B_n\) are separated. In particular, primes shared by
\(D_h\) and either quotient remain present.

If \(p\mid B_m\) and

\[
 e=v_p(B_m)>s=v_p(\alpha T),
\]

then \(p\ge5\), \(B_n\) is a unit at \(p\), and the two terms of \(Z\) have
unequal valuations. Therefore

\[
 v_p(\rho)=v_p(H)+s,
 \qquad v_p(\Delta)=v_p(H)+v_p(D_h)+e.                    \tag{5}
\]

The selected **original** prime power is

\[
                 p^{v_p(H)+s+1}\mid\Delta,
       \qquad p^{v_p(H)+s+1}\nmid\rho.                   \tag{6}
\]

It corresponds to the ideal \((3-\eta,p^{v_p(H)+s+1})\) in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|carrier
whose quotient is the full original conductor]]. The orders of 2, 3
and \(X/Y\) are taken at that actual prime power.

Every unselected component is retained in

\[
 g=H\gcd(|D_h|B_mB_n,Z)
 \le D\frac{\gcd(B_m,\alpha T)}{B_m}.                    \tag{7}
\]

Indeed, bound the \(|D_h|B_n\) factor by its full size; reduction
modulo \(B_m\) leaves a unit times \(\alpha T\).
Thus \(B_m\nmid\alpha T\) forces a prime satisfying (5) and
strictly excludes integrality. A factorization is one constructive
way to choose that prime; the proof of existence does not require one.

## A period test forces the deficit

Let \(c\) be the positive prime-to-six part of \(|\alpha|\),
and let \(r\) be the actual binary period in (2). Write

\[
 Q=B_m/\gcd(B_m,\alpha T).
\]

Since \(B_m\mid Q\alpha T\), (2) gives

\[
 q\mid cQ|D_h|.
\]

In the units modulo \(cQ|D_h|\), the element \((X/Y)^h\)
lies in the kernel of reduction modulo \(|D_h|\). That kernel
has at most \(cQ\) elements: each residue class modulo \(|D_h|\)
has exactly \(cQ\) lifts before restricting to units. Its image
modulo \(q\) has order \(r/\gcd(r,h)\), by (2). Consequently

\[
 \frac{r}{\gcd(r,h)}\le cQ,\qquad
 g\le D\frac{c\gcd(r,h)}r.                              \tag{8}
\]

In particular,

\[
                  r>c\gcd(r,h)                         \tag{9}
\]

forces \(Q>1\), and hence the exact selector (5)--(6).
For a signed S-unit amplitude, \(c=1\). Then the necessary and
sufficient test for \(B_m\nmid\alpha T\) is simply

\[
                         r\nmid h.                      \tag{10}
\]

This removes the coprime-period requirement: \(h\) may be large.
For two binary S-unit channels with unequal periods, a primitive
coefficient sequence forces at least one channel not to be
\(h\)-periodic. Apply (10) to that channel, treating the other
as the arbitrary background. Equal declared periods give \(B_m=1\)
and no such conclusion.

The nonsmooth-amplitude bound is one-way: failure of (9) leaves
the exact test \(B_m\nmid\alpha T\) available. It is not evidence
of saturation. No Bugeaud--Laurent or Chim theorem is consumed.

The strict comparison in (9) is an all-parameter exclusion under
these structural hypotheses; it has no omitted finite remainder.
It can also handle coincident channels when they are literally the
same binary sequence: combine their amplitudes first. For example,
the wide alphabet below has \(\alpha+\beta=7\cdot2^6 3^8\),
so a common binary pattern of least period greater than 7,
against a constant background, is excluded by (9). Arbitrary
independent channels of equal period do not admit that reduction.

## Controls and legal wide alphabets

Use the four blocks with numerators \(23,29,31,37\), so
\(\alpha=6\), and take background coefficients
\(V_j=23+8\delta_j\). At \(m=6,n=4,h=2,d=12\), choose
\(\delta=(1,0,0,0)\). The conductor is

\[
 D=1002826869309847855,
 \quad B_m=2326513=7\cdot127\cdot2617,
 \quad B_n=1753,\quad H=833521.
\]

Two binary channels give different selections in that same cell:

| Channel | \(T\) | \(\rho\) | \(g\) |
| --- | ---: | ---: | ---: |
| \((1,0,0,0,0,0)\) | 14348907 | 5044153877722227151 | 833521 |
| \((1,0,0,1,0,0)\) | 38236779 | 5253578227547234767 | 741000169 |

The first selects 7. In the second, both 7 and 127 divide \(T\)
and the numerator, while 2617 remains omitted. The second binary
channel has actual period 3, which does not divide \(h=2\).
Both actual words are primitive; the background has period 4.
The evidence checks every conductor component and the orders at
the selected powers.

A lifted example takes \(m=125,n=10,h=5\), with five initial
1's followed by 120 zeros, and an indicator background. It has

\[
 v_5(D)=4,\quad v_5(H)=0,\quad v_5(B_m)=2,
 \quad v_5(T)=v_5(\rho)=1.
\]

The selector is 25, although the common-period factor contributes
two additional powers of 5 to the conductor. Formula (7) keeps them.

The result also has legal examples beyond the elementary
[coefficient-width exclusions](two_channel_family.md). Use the base
block

\[
 (6,2,2,1,1,1,1,1,1,1,1),\qquad (k,a)=(11,18),
\]

and independently raise its first and second internal prefixes by
one. All four resulting blocks are positive. Their numerators are

\[
 9454697+1259712\epsilon+1679616\delta.
\]

Their range \(2939328\) exceeds \(2^{18}+3^{11}=439291\).
Give the two seam choices indicator periods 4 and 6. The primitive
word has cell \((132,216)\), and the period-four selector gives

\[
 v_5(D)=v_5(B_m)=1,\qquad v_5(H)=v_5(T)=v_5(\rho)=0.
\]

Thus it selects 5 without either width exclusion. The result allows
any periodic background for which the actual blocks in (3) exist.

## Failed isolation and the remaining extraction

Selecting from one channel without removing its overlap is false.
At \(X=32,Y=27,m=n=5\), use the channels

\[
 (0,0,0,0,1),\qquad (0,1,1,1,0).
\]

Their sums are \(1048576\) and \(2261088\), both 5-adic units.
Nevertheless the legal word has

\[
 \Delta=19205525,\qquad \rho=112725575,\qquad
 v_5(\Delta)=v_5(\rho)=2.
\]

The two contributions cancel the proposed first nonzero digit.
The post-mortem is exact: a conductor-valuation cap cannot prohibit
this numerator cancellation. Removing the common period repairs
unequal-period isolation; at equal periods it leaves quotient 1.
That case requires a different argument on the combined channel.
Increasing a prime threshold or testing a longer list of primes
does not repair the failed inference.

Binary digits are also substantive. For \(X=4,Y=3\), the
nonbinary digits \((0,7)\) have period 2 and sum \(28\), but
\(D_2=7\) divides it and its reduced denominator has order 1.
Thus (2) cannot be extended to arbitrary integer coefficients.

An extraction can now seek one two-valued S-unit difference along
the fibers of a proper background period, instead of a decomposition
into pairwise coprime channels. Explicitly, if \(n\mid d\) is proper
and \(C_j=V_{j\bmod n}+\alpha\epsilon_j\), where the full binary
sequence is not \(n\)-periodic and \(\alpha\) is a signed S-unit,
then take \(m=d\) above. This is a directly checkable condition on
the original block numerators and permits an unrestricted pattern
of binary choices. No theorem derives it from original integrality.
Generic seam channels may all have full period; changing the base
cell may also destroy equal block sums. The next missing implication
is that structural extraction, with equal-period cancellation and
coprime completed cells still explicitly outside this operation.
