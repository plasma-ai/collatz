---
name: theory/models_computation/sparse_transport/L5164_negative_seventeen_cycle_heads/_proof
title: "Proof: paid heads from the negative seventeen cycle"
desc: "Literal cycle words, exact excursion composition and an eighth-power contraction test."
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:30:00Z
---

# Proof: paid heads from the negative seventeen cycle

***

For the native shortcut S(n)=(3n-1)/2 on odd n and n/2 on even n,
direct substitution gives the cycle

\[
17,25,37,55,82,41,61,91,136,68,34,17.
\]

Each rotation has eleven letters and seven odd letters. Under T, the
negatives of these integers follow the same parity word. Thus its affine
formula, at an odd phase c, is

\[
T_{W_c}(z)=\frac{3^7}{2^{11}}(z+c)-c.
\tag{1}
\]

Let n and k satisfy the statement. The quotient (n+c)/3^(7k) is a
positive even integer. Hence p>=2^(11k+1)-c>0, p is odd, and
p=-c modulo 2^(11k). Two integer inputs congruent modulo 2^m have the
same first m shortcut parities: after each step their difference loses
one binary factor and gains only an odd factor. Therefore p follows
W_c repeated k times literally. Iterating (1) gives T^(11k)p=n.

There are two complete even runs per rotation. If the rotation starts
inside an odd run, it ends inside the corresponding next odd run;
pi is unchanged by the extra internal odd letters. The finite-fiber
identity of [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]]
therefore gives Q^(2k)pi(p)=pi(n), also for these rotations.

Put rho=(2048/2187)^k. Algebra gives

\[
p+1=\rho(n+1)-(1-\rho)(c-1)<\rho(n+1).
\tag{2}
\]

Canonicalization decreases an odd representative's rank: if
n+1=2^a3^b v, then H(pi(n))+1=2^(a+b)v<=(n+1).
Furthermore rho^8<(8/9)^(2k) is exactly 2^82<3^52 raised to k.
The incoming path gives a killed coboundary of norm at most 2k.
When n itself is canonical, (2) pays the
[[theory/models_computation/sparse_transport/L5162_paid_excursion_extension/_index|eighth-power record guard]].
For a noncanonical or evolved target its actual stored record must still
be tested; the inequality against n+1 alone does not pay it.

For the excursion, set alpha=(4/3)^i. L5162 gives
Q^i pi(n_i)=pi(H), where n_i=1+4^i3^(d-i)u and n_0=H. Substituting
n_i+1=alpha(H+1)+2(1-alpha) in (2) gives

\[
p+1=\alpha\rho(H+1)
 +\rho(c+1-2\alpha)-(c-1)<\alpha\rho(H+1).
\tag{3}
\]

The last term equals (rho-1)(c-1)+2rho(1-alpha)<0.
The path has i+2k quotient steps, so its coefficient pays if

\[
(\alpha\rho)^8\le(8/9)^{i+2k}
\quad\Longleftrightarrow\quad
2^{82k+13i}\le3^{52k+6i}.
\tag{4}
\]

For k=9i this follows from 2^751<3^474 raised to i; increasing k
preserves it because 2^82<3^52.

For the specified cylinder write u=22834846+2^76 z. At i=2,
n_2+17=18(1+8u). The residue 1+8u=0 modulo 3^117 is therefore
equivalent to the required divisibility by 3^119. It forces u=1
modulo 9, hence v3(H-1)=4 and v3(1+128u)=1. Its least z is

\[
-(1+8\cdot22834846)(8\cdot2^{76})^{-1}\pmod {3^{117}},
\]

or 64923225649723316235640600390443686132299434374300354349.
The original binary cylinder is retained, and (4) becomes the exact
integer inequality 2^1420<3^896, with charge 36. This proves the
whole positive progression, rather than only its first representative.

For a small direct example, n=8731+34992z and p=8175+32768z
have charge two. Their source is (2,2183+8748z), with excursion
valuations (d,s)=(2,1) and v3(n+5)=1. Thus both the direct OOE
guard and the sufficient excursion inequality 4s>=3d fail there.
This does not assert failure of every other head.

The identity uses the intended sign and multiplier: T(8175) is odd,
whereas the native 3x-1 and 5x+1 images are even. Their next letters
already differ. Applied natively to the negative cycle, the inverse
formula is c+rho(n-c), which fixes n=c. No control-cycle contraction
or all-source occupation estimate follows.
