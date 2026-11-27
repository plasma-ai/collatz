---
name: theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay/_proof
title: "Proof of the mixed-prime merger delay"
desc: "A shortest-path normal form and integer inverse legality keep affine images above the original source."
tags: []
sources: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T12:31:46Z
---

# Proof of the mixed-prime merger delay

***

This is an author-recorded proof of
[[theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay/_index|L5152]].

Suppose a smaller positive integer is within distance D, and choose a
shortest path to it. A functional graph has no forward step after a
reverse step on a shortest path: that pair would immediately retrace an
edge. Thus the path consists of s forward steps followed by u inverse
steps, with s+u<=D. The binary hypothesis forces all s forward letters
to be odd. Their affine map is

\[
F_s(x)=(3/2)^s(x+1)-1.
\tag{1}
\]

At a prefix of the inverse segment of length u' with q odd inverses,
write its composite with F_s as F(x)=Ax+B. Then

\[
A=2^{u'-s}3^{s-q},\qquad F(-1)=B-A\le-1.
\tag{2}
\]

The second assertion holds because both inverse affine maps,
z to 2z and z to (2z-1)/3, preserve the real interval z<=-1.
These are auxiliary coefficient evaluations, not substitutions for the
original positive integer orbit.

For any shortcut word with q odd letters and length t, its normalized
carry c satisfies

\[
F_w(z)=3^q2^{-t}z+c,\qquad 0\le c\le(3/2)^q-1.
\tag{3}
\]

Moving every even letter before the odd letters maximizes the carry;
the sum of the resulting q geometric contributions proves (3).
If C is the numerator carry of the forward word inverse to the current
inverse prefix, then

\[
B=\frac{2^{u'}}{3^q}
\left((3/2)^s-1-\frac C{2^{u'}}\right)\ge0
\quad\text{while }q\le s.
\tag{4}
\]

Also A=(3/2)^(s-q)2^(u'-q)>=1 there. Thus such prefixes cannot end
below n. If q passes s, at the first q=s the slope A is an ordinary
positive integer, and B=F(n)-An is an ordinary nonnegative integer.
If s=0, this stage is the start of the inverse segment.

For epsilon=0, induct on subsequent inverse steps. Before any odd inverse,
An is an integer divisible by 3: its ternary valuation is at least
D+s-q>=1. The legal current value F(n)=2 mod 3 therefore forces
B=2 mod 3. The next B=(2B-1)/3 is again a nonnegative integer; an
even inverse also preserves this property. Equation (2) then implies
A>=B+1>=1, so F(n)=An+B>=n.

For epsilon=1, at q=s the value F(1)=A+B is a positive integer.
Before each later odd inverse the difference F(n)-F(1)=A(n-1) is an
integer divisible by 3, again because its valuation is at least
D+s-q>=1. The inverse that is legal on F(n) is consequently legal on
F(1) and preserves its positivity. Even inverses do too. At the endpoint,

\[
2A=F(1)-F(-1)\ge2,\qquad
F(n)=F(1)+A(n-1)\ge n.
\tag{5}
\]

Both cases contradict the smaller endpoint. The bound on ternary
valuation follows from q<=u<=D-s; before an additional odd inverse
q is strictly below that bound. No irrational slope or nonintegral
inverse step is silently admitted.

For explicit witnesses set

\[
n_{D,0}=3^D\bigl(-3^{-D}\bmod 2^D\bigr),\qquad
n_{D,1}=1+3^D\bigl(-2\,3^{-D}\bmod 2^D\bigr),
\tag{6}
\]

where residues are least nonnegative residues. These are positive and
give all further witnesses by adding multiples of 6^D. The first values
for epsilon=0 are 3,27,135,1215,1215,16767; for epsilon=1 they are
1,19,55,1135,2431,33535. The first unit representative is 1, but the
same CRT class has other positive members. Arbitrarily large D rules
out a uniform finite radius, not a radius depending on the source.
