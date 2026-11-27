---
name: theory/models_computation/sparse_transport/L5156_excursion_head_family/_proof
title: "Proof of the excursion head family"
desc: "Literal inverse OE excursions, full incoming reconstruction and elementary ternary lifting."
tags: []
sources: []
created: 2026-10-26T16:40:00Z
updated: 2026-10-26T16:40:00Z
---

# Proof of the excursion head family

***

Let x be in D and use the statement's t,d,u,s. Since t is a positive
multiple of four, u has binary valuation one and is a positive ternary
unit. Put

\[
n_i=1+4^i3^{d-i}u\quad(0\le i\le d).
\tag{1}
\]

Then n_0=H(x). For i>=1, n_i=1 mod 4, and the literal complete
burst OE sends n_i to n_(i-1). Also v2(n_d+1)=1, whence

\[
\pi(n_d)=p=\left(s+1,\frac{1+2^{2d-1}u}{3^s}\right),
\qquad Q^d p=x.
\tag{2}
\]

If s>=d, then s+1>=2 and 3^(s+1)p_v=3 mod 4, so p is in D.
Comparing constant terms gives

\[
H(p)+1=(2/3)^s(2+4^d u)
<(2/3)^s(4/3)^d(2+3^d u)
\le(8/9)^d t.
\tag{3}
\]

The d predecessor states in (2) are distinct. All intermediate
n_i with 1<=i<d have pi(n_i) of first coordinate one and distinct
unit coordinates, whereas p is core. The telescoping prefix therefore
has exactly norm d and proves the claimed signed-vector identity.

An explicit smaller representative in p's fiber is

\[
y_d=(2/3)^d(n_d+1)-1.
\tag{4}
\]

It is a positive odd integer, and pi(y_d)=p. Its exact binary
valuation after adding one is d+1, so O^(d+1) is literal. The
complete word W_d=O^(d+1) E (OE)^(d-1) sends it to H(x).
Induction in the affine composition gives

\[
F_{W_d}(y)=\frac{9^d y+9^d+8^d-2\,6^d}{8^d}.
\tag{5}
\]

Here the first burst reaches n_(d-1); the remaining OE blocks follow
(1). The condition s>=d is equivalent to
u=-2*4^(-d) mod 3^d, and hence to

\[
t\equiv2-2\,3^d4^{-d}\pmod {3^{2d}}.
\tag{6}
\]

This congruence forces v3(t-2)=d; the depth domains are disjoint.
It does not set s=d: every excess valuation remains in (2).

For the incoming reconstruction, (2) gives
3^(h-1)w-1=2^(2d-1)u. Since v2(u)=1, its valuation is exactly
2d, determining d uniquely. Conversely the statement's reconstruction
gives a positive even ternary unit u: N=3^(h-1)w-1 is a ternary unit,
and dividing its exact binary valuation leaves v2(u)=1. If the
reconstructed x is core, its first depth is d and its second valuation
is h-1, proving necessity and sufficiency. There is no omitted tail.

To produce actual v=1 sources, put r=1+2*3^(d-1)m. Then

\[
u=\frac{2(4^{3^{d-1}m}-1)}{3^d},\qquad
4^{3^{d-1}m}\equiv1-3^d4^{-d}\pmod {3^{d+s}}
\tag{7}
\]

is exactly the condition that the second valuation be at least s.
The base B=4^(3^(d-1)) satisfies v3(B-1)=d and
(B-1)/3^d=1 mod 3. Both facts follow by induction from
(1+3^a z)^3. At each lift from m mod 3^k to m mod 3^(k+1),
the three choices change the next normalized digit bijectively.
Thus (7) has exactly one m class modulo 3^s, with m=2 mod 3.
Of its three next lifts, precisely two have second valuation exactly s.
They give infinite positive exponent classes; r is odd, so (r,1) is
in D. This proves existence for every d and s>=d without a density
argument. For s=d, representatives are
(d,r)=(1,5),(2,13),(3,253),(4,2377),(5,1783),(6,208009).

The complementary classes r=1+2*3^(d-1)m with m=1 mod 3 have
u=2 mod 3, so s=0. At their last inverse excursion n_d=0 mod 3.
Every predecessor of that n_d is a doubling, and n_d>H(x); this
particular branch cannot give descent. It does not exclude other
inverse branches or later forward endpoints.

At fixed d and exact s=d, the admissible r classes have output first
coordinate d+1 and an output unit proportional to 2^r. Therefore
a(r,1)/a(P(r,1)) is unbounded. The original source weight must be
transported without replacing it by a(P(r,1)).

This is an author-recorded integer argument. No claim about all
positive orbits follows from the infinite family alone.
