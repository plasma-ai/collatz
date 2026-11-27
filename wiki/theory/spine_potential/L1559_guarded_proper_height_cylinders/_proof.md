---
name: theory/spine_potential/L1559_guarded_proper_height_cylinders/_proof
desc: Fixed-valuation affine prices certify whole ordinary cylinders, including a length-9117 mixed word outside all earlier homogeneous classes.
tags: []
sources: []
created: 2026-10-27T10:25:00Z
updated: 2026-10-27T10:25:00Z
---

# theory/spine_potential/L1559_guarded_proper_height_cylinders/_proof

***

## General lifting test

The definition gives \(J(n)=(n+1)^9/2^{8d}\).
For \(m(n)+1=a(n+1)+\beta\), with both shifted valuations fixed,
\[
 \frac{J(m(n))}{J(n)}
 =2^{8(d-e)}\left(a+\frac{\beta}{n+1}\right)^9.       \tag{1}
\]
For \(n\geq n_0\), the positive inner factor lies between its value at
\(n_0\) and its limit \(a>0\). Bounding both endpoints therefore bounds
every point. This is only a price test: the progression must separately
preserve full endpoint integrality and literal words.

For a word \(w\) of length \(L\), \(p\) ones and carry \(C\),
\(F_w(n)=(3^p n+C)/2^L\). An integral input with integral output forces
the entire literal word, by induction modulo two. This supplies all
parities below, not just real affine equality.

## A larger donor at the first endpoint

Let \(n=435+648r\), \(r\geq0\), and \(m=(256n+15)/81\).
Then \(n\equiv3\pmod8\), \(n\equiv30\pmod{81}\), and
\[
 m+1=\frac{32(8n+3)}{81},\qquad
 F_{111110000}(m)=\frac{243m+211}{512}
               =\frac{3n+1}{2}=T(n).
\]
The two shifted valuations are 2 and 5. Thus
\[
 \frac{J(m)}{J(n)}
 =\frac{2^{48}}{3^{36}}
   \left(\frac{n+3/8}{n+1}\right)^9
 <\frac1{512},
\]
using \(2^{57}<3^{36}\). The donor is larger than \(n\), but its
height is smaller. The relative clock is \(81/256\).

This row also has the donor \((m-1)/2\), with half of \(J(m)\) and
literal word \(11110100\) to the same endpoint. All words and valuations
are checked directly.

## A variable-burst same-cofactor family

Put \(u=01000001\), \(v=01011100\). Direct carries give
\[
 F_u(x)=\frac{9x+134}{256},\qquad
 F_v(x)=\frac{81x+206}{256}.
\]
For \(D\geq3\), positive odd \(q\), and
\(3^{D+2}q\equiv-125\pmod{256}\), let
\(n=2^Dq-1\), \(m=2^{D-2}q-1\). The initial odd bursts and the suffixes
give
\[
 F_{1^D u}(n)=F_{1^{D-2}v}(m)
            =\frac{3^{D+2}q+125}{256}\in\mathbb Z_{>0}.
\]
The guard forces literal paths, and \(J(m)=J(n)/4\).
For \(q=1\), the guard is \(D\equiv31\pmod{64}\).
No restriction to bounded \(D\) is made.

## Three mixed-word cylinders

The exact words below are retained as mathematical inputs in
the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence/_index|evidence assets]].
Each is replayed directly in the author check from its
specified integer seed; no cached orbit output is an input.

For source 31, the first word to endpoint 23 has length 56 and 35
ones; donor 15 reaches 23 by word \(1\). For all \(r\geq0\), put
\[
 n=31+2^{60}r,\qquad m=15+32\cdot3^{34}r.
\]
The source increment is divisible by \(2^{56}\), and the induced
endpoint increments agree exactly. Both endpoints stay integral,
so both words remain literal. Also \(v_2(n+1)=5\),
\(v_2(m+1)=4\), and
\[
 \frac{J(m)}{J(n)}
 =\frac12\left(\frac{1+2\cdot3^{34}r}{1+2^{55}r}\right)^9
 \leq\frac12
\]
by \(2\cdot3^{34}<2^{55}\).

For source \(32767=2^{15}-1\), the retained word to 29 has length
72 and 39 ones. The retained word from 127 to 29 has length 18 and
10 ones. Set
\[
 n=32767+2^{72}r,\qquad m=127+2^{18}3^{29}r.
\]
The source and donor endpoint increments are both \(3^{39}r\).
The fixed shifted valuations are 15 and 7, so
\[
 \frac{J(m)}{J(n)}
 =\frac1{256}
   \left(\frac{1+2^{11}3^{29}r}{1+2^{57}r}\right)^9
 \leq\frac1{256}
\]
by \(3^{29}<2^{46}\). The relative affine slope \(3^{29}/2^{54}\)
is mixed, rather than a pure dyadic change of the shifted centre.

Finally the retained first-1 word for \(2^{997}-1\) has length 9117
and 5123 ones. For
\[
 n=2^{997}-1+2^{9119}r,\qquad
 m=1+4\cdot3^{5123}r,
\]
its affine formula gives \(T^{9117}(n)=m\), with no donor steps.
The shifted valuations are 997 and 1. Consequently
\[
 \frac{J(m)}{J(n)}
 =2^{-996}\left(\frac{1+2\cdot3^{5123}r}
                         {1+2^{8122}r}\right)^9
 \leq2^{-996},
\]
using the exact integer inequality \(2\cdot3^{5123}<2^{8122}\).
This is a whole ordinary cylinder, although its base word was obtained
from a completed finite orbit.

## Complete finite comparisons and controls

At \(T(n)=(3n+1)/2\), any head with clock greater than \(3/2\) has
source less than \(n+1/3\), hence at most \(n\): every nonempty
positive word has nonnegative carry. The program traces all such
sources through their complete eventual \(1,2\) cycles. For
\(n=435,1083,2379\) the endpoint is outside that cycle and no greater
clock occurs. This is an all-length finite-source result. At \(n=1731\)
the displayed counterexample prevents extending it to the whole row.

The first two odd letters of the prescribed long bursts fail under
both \(3x-1\) and \(5x+1\) when the input is \(3\bmod4\).
The proof uses the plus-three affine constants and their full
congruences. It gives no universal coverage, no bound on the length
needed at an arbitrary source, and no termination proof for the
method of producing base words.
