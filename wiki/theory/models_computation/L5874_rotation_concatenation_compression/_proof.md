---
name: theory/models_computation/L5874_rotation_concatenation_compression/_proof
title: "Proof of L5874"
desc: "A unit sum of rotation slopes transfers integrality from a concatenation to its shorter template, with integer terminal recovery."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of L5874

***

For the word affine map \(F_v(x)=(3^{|v|_1}x+B(v))/2^{|v|}\),
let \(x(u)=B(u)/D_0\). Its phase after \(t\) steps is

\[
 x(\operatorname{rot}^t u)=\frac{3^{a_t}}{2^t}x(u)
                         +\frac{B(u_{<t})}{2^t}.
\]

Multiplying by \(D_0\) gives
\(B(\operatorname{rot}^t u)\equiv3^{a_t}2^{-t}B(u)\pmod{D_0}\).
All rotations have length \(m\) and one count \(j\), and
\(3^j\equiv2^m\pmod{D_0}\). Composing the \(r\) blocks therefore gives

\[
 B(w)\equiv2^{(r-1)m}S B(u)\pmod{D_0}.
\]

The original conductor \(2^{rm}-3^{rj}\) is divisible by \(D_0\).
Source integrality and the unit hypothesis imply \(D_0\mid B(u)\),
which makes the shorter periodic point integral and positive.

If \(u\) is terminal, \(m=2j\), so \(w\) has \(n=2k\).
Multiplying its literal positive integer branch equations gives
\(2^n/3^k=\prod_{\text{odd }y}(1+1/(3y))\le(4/3)^k\).
Equality forces every odd state to be 1, hence \(w\) terminal.
On a least-period nonterminal source, a shorter integer template would
either violate minimality or be terminal, the latter just excluded.

The unit condition cannot be omitted on the basis of a modular sum.
For two arbitrary equal-count blocks \(v_1,v_2\) of counts \((m,j)\),
write \(D_0=2^m-3^j\), \(C=2^m+3^j\). These odd integers are coprime.
Direct composition gives exactly the two requirements

\[
 B(v_1)+B(v_2)\equiv0\pmod{D_0},\qquad
 B(v_1)-B(v_2)\equiv0\pmod C.
\]

Only together are they equivalent to integrality of \(v_1v_2\).
For \(v_1=1001,v_2=0110\), the shorter points are \(11/7,10/7\),
whose sum is 3, while the concatenation point is \(37/25\).
The missing cofactor \(C=25\) prevents inference of an integer cycle.
Every word with total counts \((2m,2j)\) does admit a balanced cut:
the one count of a moving length-\(m\) window changes by at most 1,
and opposite windows have complementary counts. This supplies a cut,
not either missing congruence.

**Controls and scope.** The integer inequality above, coefficient 3,
and positive unit supply terminal recovery. A rational source such as
\(5/7\), whose word \(1100\) is a cyclic rotation of the concatenation
\(10\,01\), need not recover from its terminal template. Negative-unit
and quinary native controls have different product factors. The operation
uses an entire cyclic segmentation and a unit test, not a globally
positive-integer-preserving Boolean window rule. Coverage fails already
when source length and one count are coprime.
