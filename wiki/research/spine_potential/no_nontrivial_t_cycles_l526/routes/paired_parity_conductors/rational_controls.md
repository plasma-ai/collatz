---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/rational_controls
title: Rational controls for complementary carry transport
desc: |
  Positive primitive rational words defeat complementary content transport,
  even when both carry gcds are almost their full conductors. The explicit
  two-period family loses more than 2^(A/2) of its original gcd.
tags: []
sources: []
created: 2026-10-21T21:26:17Z
updated: 2026-10-21T21:26:17Z
---

# Rational controls for complementary carry transport

These author-recorded calculations by Plasma AI test the proposed
[paired-conductor transfer](_index.md). They retain the original
\(g=\gcd(2^A-3^K,C(w))\). Every source word here is outside the
positive integral target. The failures require any successful transfer
to use that exact hypothesis; they do not refute L526 or its proposed
positive-integer supplier.

## A small complete-modulus control

Take the primitive chronological word
\[
                         w=1000011111.
\]
Its complete data are
\[
 \begin{aligned}
 A&=10,&K&=6,&D&=295,&C_0&=6995,&g&=5,\\
 E&=943,&F_0&=130,&h&=1.
 \end{aligned}
\]
Its source states, all greater than 1, are
\[
 \frac1{59}(1399,2128,1064,532,266,133,229,373,589,913),
\]
and its complementary states are
\[
 \frac1{943}(130,65,569,1325,2459,4160,2080,1040,520,260).
\]
Both are genuine rational cycles with exact unit forcing and the
prescribed parities in the odd-denominator rational ring. The full
source gcd 5 divides neither \(E\) nor \(h\). In particular,
\(F_0,F_1\) are divisible by 5, but that edge is complementary
even; \(F_2=569\) is not divisible by 5. This defeats an attempted
two-cut transfer that omits which row carries the unit forcing.

The source denominator 59 is a unit modulo 5. Reducing these source
states modulo 5 and choosing positive integer representatives of the
same parities gives, for example,
\[
                    n=(11,12,16,18,14,17,11,17,11,17).
\]
Every cyclic row \(2n_{i+1}-3^{b_i}n_i-b_i\) is divisible by
10, but these errors are not all zero. Thus positivity, integer
representatives, prescribed parity and all original-modulus
congruences still do not force \(5\mid E\). Exact unit-forcing
integer rows remain essential; this list is not an integer cycle.

The same complementary orbit tests reciprocal normalization. Its
least numerator is 65, below the common denominator 943, but its
largest numerator is 4160. Since every numerator is coprime to 943,
the common denominator after reciprocation is the lcm of all ten
numerators, which exceeds 943. The attractive decrease at one cut
does not price the complete cycle.

The independent word \(1000110111\) has the same
\((A,K,D,g,E,h)=(10,6,295,5,943,1)\), with
\(C_0=4835,F_0=178\). It provides another small control,
not a statistical sample or an excluded integral case.

## Almost full content on both sides still fails

Use the author-recorded
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725
two-period construction]], whose
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/large_gcd_families|complete
proof]] supplies primitivity, its original numerator and gcd bounds.
For coprime integers \(p,q\ge8\), put \(d=2pq\). Define
\(a_j\in\{0,1\}\), for \(0\le j<d\), by marking even positions
\(j\) with \(p\mid j/2\) and odd positions with
\(q\mid(j-1)/2\). Read indices cyclically. Concatenate the
exponent blocks
\[
                    (2,1,2+a_{j+1}-a_j).
\]
Then \(A=5d,K=3d,D=32^d-27^d\), and the source word is
primitive. Its binary encoding is primitive too: a repeated binary
word starting at an odd cut would repeat its list of positive gaps
between ones.

The cited source formula gives
\[
 \frac{29}{10}<x_0<3,\qquad
 \log_2g>A-10(p+q)-1,\qquad
 \log_2(D/g)<10(p+q)-\log_2 295.                              \tag{11}
\]
In particular the source is not integral. All source states exceed
1, uniformly in the parameters. Indeed at block starts
\(U_j=2^{a_j}x_j\) satisfies
\[
                 U_{j+1}=(27U_j+29\,2^{a_j})/32.
\]
Its positive cyclic solution is a weighted average of the fixed
values \(29/5\) and \(58/5\), with both values used. Thus
\(x_j>29/10\). The next odd state is
\((3x_j+1)/4>97/40>1\), and the following one is
\((3(3x_j+1)/4+1)/2>1\). The intervening shortcut states
are no smaller than their following odd endpoints.

Let \(y_j\) denote the complementary value at block start \(j\).
If \(\delta=a_{j+1}-a_j\), the complementary binary block is
\(0100\,1^{1+\delta}\). Its exact map gives
\[
 y_{j+1}+1=\frac9{32}(3/2)^\delta(y_j+6).
\]
Set \(Z_j=(2/3)^{a_j}(y_j+1)\). The full recurrence becomes
\[
                   Z_{j+1}=\frac9{32}
                       \bigl(Z_j+5(2/3)^{a_j}\bigr).          \tag{12}
\]
Because \((2/3)^{a_j}=1-a_j/3\) and \(a_0=1\), its cyclic
geometric sum is
\[
 y_0=\frac{89}{46}-\frac{45}{2}
       \left(\frac{9^{2p-1}}{32^{2p}-9^{2p}}
       +\frac{32\,9^{2q-2}}{32^{2q}-9^{2q}}\right).            \tag{13}
\]
For example, the constant part of \(Z_0\) is \(45/23\).
The two marked sums have steps \(2p\) and \(2q\), respectively.
Multiplication by \(3/2\) and subtraction of 1 give (13).
This formula is also checked directly from the literal complemented
word, without using (12) in that reconstruction.

Write \(H_\ell=32^\ell-9^\ell\), so \(E=H_d\). The same
Euclidean exponent identity as in L725 gives
\[
 H_2=943,\qquad
 L_*=\operatorname{lcm}(H_{2p},H_{2q})
       =H_{2p}H_{2q}/943,\qquad L_*\mid E.
\]
Also \(23\mid L_*\). Formula (13) has denominator dividing
\(2L_*\); its literal carry expression \(F_0/E\) has odd
denominator, so its reduced denominator divides \(L_*\).
No prime power is canceled without this argument. Since
\(E>2^{A-1}\),
\[
                h\ge E/L_*,\qquad
                \log_2h>A-10(p+q)-1.                         \tag{14}
\]
The source and complementary reduced denominators both have
\(O(p+q)\) bits, while both complete carry gcds have
\(A-O(p+q)\) bits.

Nevertheless define the exact original content lost by
complementation as
\[
                       \ell=g/\gcd(g,h).
\]
Equation (4) of the paired account, with \(2K-A=d\), gives
\[
 \gcd(g,h)\le\gcd(D,E)\le3^d-1<2^{2d}.
\]
Consequently
\[
                  \log_2\ell>\frac35A-10(p+q)-1.              \tag{15}
\]
For \(p=n,q=n+1,n\ge20\), this exceeds \(A/2\):
the required inequality is \(n(n+1)>20n+11\), true at 20
and increasing thereafter. Any positive integer multiplier \(m\) with
\(g\mid mh\) must be divisible by \(\ell\). Thus no multiplier
at most \(2^{A/2}\) repairs the rational content transfer in
this family.

At the retained literal input \((p,q)=(20,21)\), one has
\(A=4200,K=2520\). The source denominator has 397 bits,
\(g\) has 3804 bits, \(h\) has 3803 bits, and \(\ell\)
has 3711 bits. The [evidence](evidence/_index.md) reconstructs
these integers and checks \(\ell^2>2^A\). The universal
conclusion rests on (11)--(15), not on this one input.

## What the controls decide

Positivity, primitivity, exact rational unit forcing, small
denominators and near-full gcds on both sides do not imply
cross-divisibility. The two contents may share only an exponentially
smaller part. A small untracked cofactor cannot repair the inference.

The failed relaxation replaces denominator exactly 1 by a denominator
of subexponential height. That replacement is false, even with the
paired data retained. Retrying it with more samples or a better
constant cannot supply the positive-integer step. A worthwhile retry
must construct an operation at denominator exactly 1, or replace the
paired transfer by a different sufficient arithmetic mechanism.
