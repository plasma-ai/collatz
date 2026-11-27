---
name: theory/models_computation/L9249_rational_companion_entrance/_proof
title: "Proof: Finite ordinary entrance of rational companions"
desc: "Rational companions with odd numerator above one enter the ordinary integers in finite time, with explicit height, clock and original-price bounds."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# Proof: Finite ordinary entrance of rational companions

***

Write \(v=x+1>0\). Its branches are \(3v/2,(3v+1)/4,(v+1)/4\).
At \(v=n/3^d\) in lowest terms, each \(o\) or \(u\) removes exactly
one factor three from the denominator; \(p\) preserves it. A run of
\(p\)'s at fixed \(d>0\) satisfies

\[
n_j-3^{d-1}=(n_0-3^{d-1})/4^j.
\]

It can be infinite only at \(v=1/3\). The positive inverse orbit of this
point is exactly

\[
\{2^j/3^{j+1}:j\ge0\}\ \cup\ \{2^j/3^{j+2}:j\ge0\}.
\]

Indeed the inverse maps are \(2v/3,(4v-1)/3,4v-1\). From \(1/3\)
they give \(2/9,1/9,1/3\); below \(1/4\) only the first is positive.
All of these inverse branches obey their binary guards. Since odd \(A>1\)
occurs in neither set, every fixed-denominator stage ends, and after exactly
\(D\) cancellations there is a positive ordinary integer \(M+1\).

The map \(p\) does not increase \(\max(v,1)\); each other letter
increases it by at most \(3/2\). Thus
\(M+1\le(3/2)^D\max(A/3^D,1)\), which is the stated height bound.
The affine formula gives the nonnegative integer \(C_D\).

For the clock bound let \(Q=\max(A,3^D)\), \(B=\lceil\log_2Q\rceil\).
After \(j\) cancellations, the numerator is at most \(Q/2^j\), by the
same maximum argument with denominator \(3^{D-j}\). In a \(p\) block,
the nonzero integer \(3n-3^d\) is divided by four at each step. Its
absolute value is at most \(3Q\), so this block's binary count is at most
\(B+2\). There are at most \(D\) blocks and \(D\) cancelling letters,
each costing at most two binary units. Therefore \(b_D\le D(B+4)\).

For the normalized family, \(A>1\) is odd and prime to three. If
\(\lceil r/4\rceil\le D\le5r\), then

\[
\frac{A}{2^D}<\frac9{2^{H+1}}(9/2^{1/4})^r<8^r,
\qquad (3/2)^D\le(243/32)^r<8^r.
\]

Here \(H\ge4\), \(9^4<2\cdot8^4\) and \(243<256\).
The general height bound proves \(M<8^r-1<n\). Outside this sufficient
range, the exact price condition is \(A+C_D<2^{b_D}(n+1)\).

Finally an actual tail with counts \((a,b)\) and constant \(C\), and
the proposed alternative word \(G\), obey the ordinary identity

\[
\frac{3^a(3^H A)+C}{2^b}
=\frac{3^{a+H+D}(A/3^D)+C}{2^b}.
\]

Every binary guard of \(G\) holds: a failed guard gives negative 2-adic
valuation, which later odd-slope forward letters cannot remove, contradicting
the integral final value. Its \(a+H+D>D\) cancelling letters pass the
first ordinary entrance. Its remaining path is therefore a literal ordinary
path from \(M\) to the target's endpoint. Together with \(M<n\), this
is an original-preserving capture.

The explicit sharper-height counterexample is replayed by the literal word
`pouuoooppuopoouopuoooooouopoopuopooooooou` from \(5/3^{33}-1\).
It ends at ten after binary count 57. This rejects \(M\le A\), while
respecting the stated maximum bound.
