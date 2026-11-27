---
name: theory/spine_potential/L1567_short_suffix_merger_rigidity/_proof
desc: The two affine rows either have identical leading terms or leave a nonzero integer divisible by a large power of three; the original donor price then forces a linear suffix clock.
tags: []
sources: []
created: 2026-10-28T07:54:00Z
updated: 2026-10-28T08:23:53Z
---

# theory/spine_potential/L1567_short_suffix_merger_rigidity/_proof

## Exact row and carry bounds

A chronological binary word \(w\) of length \(\ell\), with \(o_w\)
odd letters, has affine row

\[
T_w(x)=\frac{3^{o_w}x+c_w}{2^\ell},
\qquad 0\le c_w\le3^\ell-2^\ell.
\]

The upper bound follows by induction: an even letter leaves the
carry unchanged, and an odd letter replaces it by \(3c_w+2^\ell\).
The all-odd word attains the upper bound. These algebraic rows
describe the orbit only when the stated words are literal.

Put

\[
b_u=c_u-5\cdot3^{o_u},\qquad b_v=c_v-3^{o_v}.
\]

Their absolute values obey

\[
|b_u|\le5\cdot3^t,\qquad |b_v|\le3^s.
\]

Equality of the two endpoints, after multiplication by \(2^L\),
gives

\[
A:=3^{2r+o_u}2^{L-t}
       -q3^{d+o_v}2^{L-s}
   =2^{L-s}b_v-2^{L-t}b_u.
\]

The right side has absolute value at most \(6\cdot3^L\):
use \(2^{L-t}3^t\le3^L\) and its analogue for \(s\).
If \(A\ne0\), then

\[
3^{\min(2r+o_u,\ d+o_v+v_3(q))}
   \le |A|\le6\cdot3^L<3^{L+2}.
\]

All exponents are integers. This proves

\[
L\ge\min(2r+o_u,\ d+o_v+v_3(q))-1
 \ge\min(2r,d)-1.
\]

If \(A=0\), the two-adic valuations on its two positive terms
are equal because \(q\) is odd. Hence \(t=s\). Unique factorization
then gives \(q=3^b\), \(b\ge0\), and
\(2r+o_u=d+b+o_v\). The remaining equality gives \(b_u=b_v\).
For these fixed data the two suffix rows at \(P-5\) and
\(q3^{d-2r}P-1\) are identical rational affine functions of \(P\).
Their literal domains may still impose parity conditions.

## Retaining the original price

Assume \(r\ge3\), and write \(a=\log_2 3\).
The original source has shifted depth two, and thus

\[
J(8^r-5)=4(2^{3r-2}-1)^9<2^{27r-16}.
\]

The paid donor condition therefore gives

\[
\log_2q<3r-\frac{16}{9}-\frac d9.
\]

Let \(z\) be the common endpoint. Every positive shortcut step
satisfies \(T(x)\ge x/2\), so

\[
z\ge\frac{9^r-5}{2^t}>\frac{9^r}{2^{t+1}}.
\]

Also \(T(x)+1\le(3/2)(x+1)\) for each positive integer \(x\).
Consequently the donor suffix satisfies

\[
z+1\le(3/2)^s q3^d.
\]

Combining the strict logarithmic bounds yields

\[
(2a-3)r+\frac79
 <t+(a-1)s+\left(a-\frac19\right)d. \tag{1}
\]

In the nonidentity case, if \(L<2r-1\), the first part implies
\(d\le L+1\). Substitute this and \(s,t\le L\) into (1):

\[
(2a-3)r+\frac79
 <\left(2a-\frac19\right)L+a-\frac19.
\]

This is the claimed strict lower bound on \(L\).
If \(L\ge2r-1\), the same claimed bound is weaker: multiplying
by its positive denominator, the difference at \(L=2r-1\)
is

\[
\left(2a+\frac{25}{9}\right)r-a-\frac79>0.
\]

Thus both cases are covered. The slope
\((2a-3)/(2a-1/9)\) is positive, since \(9>8\).

## Controls and limits

This proof uses actual positive integer endpoints, an odd integer
cofactor, literal words and the unchanged original height. A rational
cofactor can remove the integer divisibility used in the first part.
The statement is about finite mergers; it makes no inference from
a density of parity words to one infinite integer orbit.

The divisibility mechanism has analogous versions for other odd
multipliers and either sign of the additive constant. That does
not contradict their nontrivial cycles or suspected divergent
orbits: it supplies no universal merger. The particular original
prefix, the factor \(9^r\), and the height comparison above are for
the positive \(3x+1\) map.

The theorem allows source-dependent affine identities of unbounded
length. It also allows arbitrary longer donor words, including those
with a nonternary odd cofactor. Those are exactly the repairs it
does not decide.
