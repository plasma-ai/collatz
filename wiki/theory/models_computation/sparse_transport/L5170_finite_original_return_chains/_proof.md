---
name: theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_proof
title: "Proof: finite return chains with unchanged original records"
desc: "Every finite sequence of expanding closed returns is realized by one original pair of ranks R and R/2 without forward rank payment."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Proof: finite return chains with unchanged original records

***

Use Ck=8*3^k+295*2^k from L5169. A composition is
(AY+C)/D, with A=1,C=0,D=1 initially and update

\[
A'=3^kA,\qquad C'=3^kC+C_kD,\qquad D'=2^{k+11}D.
\tag{1}
\]

A is odd and D a power of two. The complete sequence guard is
AY+C=0 modD, one residue class modulo D. Final integrality implies
every intermediate integrality: a negative 2-adic valuation cannot
become nonnegative under (3^kY+Ck)/2^(k+11), because Ck is integral
and the multiplier 3^k is odd. L5169 then supplies all literal guards.

Append an additional k=19, imposing its guard but stopping the claimed
path before that extra word. This guarantees the same binary phase at
the last claimed endpoint. Intersect the resulting binary congruence with

\[
Y_0=3^{14}-1\pmod{3^{15}}.
\tag{2}
\]

The Chinese remainder theorem gives arbitrarily large positive Y0.
Set v=(Y0+1)/3^14. The first binary guard gives Y0=-8 mod2^19;
hence v is odd and v=1 mod64. Equation (2) gives v=1 mod3.
The stated H and p therefore have canonical ranks R and R/2. Their
initial odd blocks reach (3Y0+2,Y0) at clocks (15,14). Composition
now realizes the prescribed finite sequence with this same original pair.

It remains to check rank at every intermediate H-side time. At each
macro start, Y=2 mod3 and Y=-8 mod128: this holds initially and
subsequently by L5169 and the next imposed binary guard. Let
w=(Y+8)/2^k, r=k-6, Z=3^(k-4)w and M=(27Z+13)/256.
Then w is a positive 3-unit. The entry rank is (3Y+4)/2. The early
even run and long odd block of WX have rank

\[
R_{\rm low}=2^{k-4}w=\frac{Y+8}{16}.
\tag{3}
\]

After that block the successive canonical ranks, including the short
odd bursts, are

\[
\frac{Z+7}{8},\quad
\frac{3Z+37}{32},\quad
\frac{9Z+175}{128},\quad
\frac{27Z+781}{512}.
\tag{4}
\]

For example the first even endpoint is Z-1 with v2(Z-1)=3, and
the next is (3Z+5)/16 with valuation 1. Stripping their powers
of two gives the first two ranks. The next endpoints are
(9Z+47)/64 and (27Z+269)/256, both of valuation 1, giving the
last two. Each odd-part-plus-one numerator is a 3-unit. The final
short odd block keeps rank (M+3)/2 until the next even endpoint.
Thus rank is constant between the listed transitions.

The values (4) decrease in order for Z>9. Their last is greater than
Rlow for k>=19, using 3^(k-1)>2^(k+5). The entry rank is larger
than Rlow too. The final boundary has rank (3Y'+4)/2, because its
next guard was retained. It exceeds (M+3)/2 by (M+11)/16.
This covers every literal time of the macro.

Every macro increases Y. Since R=2^15*(Y0+1)/3^14,

\[
\frac{(Y_0+8)/16}{R}
=\frac{3^{14}}{2^{19}}\frac{Y_0+8}{Y_0+1}>1.
\tag{5}
\]

All post-initial ranks exceed R. In the initial O^15 prefix the
intermediate odd values have plus-one coordinate 2^(15-t)*3^t*v,
so their canonical rank is R for t<15. This proves the whole window.

Every construction selects its original v once. Increasing the length
of the prescribed finite word can require a different v; the quantifiers
do not yield one infinite integer trajectory. The companion retains
original rank R/2, but its eventual merger with H, and mergers involving
other smaller partners, are not asserted or excluded by this proposition.
