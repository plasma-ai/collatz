---
name: theory/g1_tower/L3325_wide_contact_image_stabilization/_proof
desc: |
  A primitive coisotropic lattice gives sharp local image determinants;
  Bezout nesting then proves finite degree stabilization.
tags: []
sources: []
created: 2026-10-28T15:50:00Z
updated: 2026-10-28T16:36:45Z
---

# theory/g1_tower/L3325_wide_contact_image_stabilization/_proof

This is an author-recorded proof of the
[[theory/g1_tower/L3325_wide_contact_image_stabilization/_index|full integral image statement]].
All coefficient lattices below are complete intersections with the stated
integer ring. No selected rational nullspace basis is substituted for one.

## Cross determinants give the divisibility

For two contact pairs define C=A_1 B_2-A_2 B_1. The forward contact
implies z^p divides C. The backward contact implies deg C<=2N-q:
write C=A_1(B_2+A_2 g)-A_2(B_1+A_1 g) as a Laurent series at infinity.
Thus C is an integer polynomial supported in degrees p through 2N-q.
Every determinant of two evaluated image vectors is

\[
b^{2N}C(a/b)
=\sum_{j=p}^{2N-q}c_j a^j b^{2N-j}.
\]

It is divisible by a^p b^q. For N>=p+q the two contact pairs
(z^p,0) and (0,z^p) are legal and have independent images. Hence the image
is a rank-two lattice. Its index is the positive gcd of all its two-row
determinants. It remains to prove that this gcd has no additional prime
valuation.

## A local contact pairing

Let R=Z_ell, let m>=1, and let F(z) be any power series over Q_ell.
On polynomial pairs of degree at most m use the alternating form

\[
\Omega((A,B),(C,D))=\operatorname{coeff}_{z^m}(AD-BC).
\]

On the standard R coefficient lattice this is unimodular: A_j pairs
with B_(m-j), with coefficient one. Let V be the rational subspace
defined by B+A F=O(z^m). The m constraints are independent because their
B_0,...,B_(m-1) coefficients form an identity matrix.

The symplectic dual vector of the n-th constraint, 0<=n<m, can be taken
as

\[
\left(z^{m-n},
 -\sum_{k=0}^{n}F_k z^{m-n+k}\right).
\]

It belongs to V: multiplication by F cancels every coefficient below
degree m. Consequently V^perp is contained in V and has dimension m.
The space V is coisotropic, meaning precisely this containment.

Put L=V^perp intersect R^(2m+2). This is a primitive isotropic
R-submodule: if ell times an integral vector belongs to L, that vector
already lies in its rational span V^perp. A primitive isotropic submodule
of a unimodular alternating lattice extends to a symplectic basis. Here
is the needed elementary argument. Choose a primitive vector in the
submodule. Unimodularity supplies an integral partner whose pairing is
one. Split off this hyperbolic pair, project the remaining isotropic
vectors to its orthogonal complement, and repeat. Primitivity is preserved
in the complement. This induction uses no division by two and applies
also when ell=2.

It follows that L^perp/L is a unimodular alternating lattice of rank two.
Moreover L^perp=V intersect R^(2m+2), because the rational span of L is
V^perp. Therefore there are integral local contact pairs v,w with
Omega(v,w)=1.

Their integer-local cross polynomial is z^m H(z), where H(0)=1.
For any x in ell R, H(x) is a unit. Thus the determinant of their values
at x has valuation exactly m v_ell(x). Every local contact pair has
determinant divisible by x^m in this valuation sense, so this exponent is
sharp.

This local conclusion applies to the original integral coefficient
lattice. Clear the finite rational contact equations to an integer
matrix. Its integer kernel is saturated; an integral unimodular normal
form shows that tensoring it with Z_ell gives the full local kernel.
The valuation of the integer image index is therefore the valuation of
its localized determinant ideal. A unit determinant combination over
Z_ell rules out any extra ell factor in that integer ideal.

## Sharpness at every prime

Suppose ell divides a. Since gcd(a,b)=1, x=a/b belongs to ell Z_ell
and b is a unit there. Apply the local pairing with m=p and the forward
jet f. The resulting polynomial pairs have degrees at most p. Since
N>=p+q, they automatically satisfy the backward contact: their highest
power is at most p<=N-q. Embedding them into degree N multiplies each
evaluation by the local unit b^(N-p). The exact minimum determinant
valuation is therefore p v_ell(a).

Suppose ell divides b. Put w=1/z and x=b/a in ell Z_ell. Apply the
same pairing with m=q to the series g(1/w). If its local polynomial
pairs are (Atilde(w),Btilde(w)), embed them as

\[
(A(z),B(z))=
\left(z^N\widetilde A(1/z),z^N\widetilde B(1/z)\right).
\]

Their smallest power is at least N-q>=p, so the forward contact is
automatic. The local contact of order q becomes the required backward
contact. Their evaluated images are

\[
a^N\left(\widetilde A(b/a),\widetilde B(b/a)\right).
\]

Since a is a local unit, their minimum determinant valuation is exactly
q v_ell(b).

Finally suppose ell divides neither a nor b. The explicit pairs
(z^p,0) and (0,z^p) have determinant
a^(2p)b^(2N-2p), an ell-adic unit. No coefficient-denominator hypothesis
on f or g is needed: these two pairs satisfy the contacts without using
any jet coefficient.

Combining these prime valuations gives

\[
[\mathbb Z^2:I_N]=|a|^p b^q\qquad(N\ge p+q).
\]

## Exact nesting and stabilization

Choose integers r,s with rb+sa=1. Multiplication of a contact pair by
r+s z preserves its forward order and increases its allowed backward
degree by at most one. It maps K_N into K_(N+1), and

\[
b^{N+1}(r+s a/b)(A(a/b),B(a/b))
=b^N(A(a/b),B(a/b)).
\]

Thus I_N is contained in I_(N+1) without any rescaling or saturation.
For N>=p+q the two full-rank lattices have the same index, hence are
equal. This proves stabilization at I_(p+q).

For p=q=1, f=g=0 and N=1, both coefficients of B must vanish, so the
image has rank one. At N=2 the preceding theorem gives index |a|b.
Thus p+q-1 is not a universal stabilization threshold.

## The sharper threshold for normal constants

Assume f_0=0 and g_0=1/t with t a nonzero integer, and first take
N=p+q-1. At a prime ell dividing a, use the forward degree-p local
contact space above. Its radical contains the integral vector (z^p,0):
the pairing of this vector with (A,B) is B_0, which vanishes since
f_0=0. Adding a multiple of this radical vector changes A_p by that
multiple and leaves the pairing unchanged. Adjust both members of the
unit-pairing pair to satisfy

\[
A_p+tB_p=0.
\]

These degree-p pairs now satisfy the backward contact at degree
N=p+q-1: its only potentially nonzero equation is
B_p+A_p/t=0. The remaining backward coefficients exceed degree p.
The same local determinant argument therefore gives the sharp
p v_ell(a). No division by t is used in the adjustment.

At a prime dividing b, use the reversed degree-q contact for g(1/w).
Its radical contains (t w^q,-w^q), because its pairing with (C,D) is
tD_0+C_0=0. Adding a multiple of this integral radical vector sets
the top B coefficient to zero, while preserving the unit pairing.
Embed the adjusted pair as z^N times its reversal. Its lowest possible
power is p-1. The sole remaining forward equation is at that power;
it holds because the B coefficient there is zero and f_0=0.
This gives the sharp q v_ell(b).

At every other prime the legal pairs

\[
(z^{p-1},0),\qquad (t z^p,-z^p)
\]

have cross polynomial -z^(2p-1), whose evaluated determinant is a
local unit. They also prove rank two over the rationals. The cross
divisibility proved earlier still applies at this degree, so the full
index is |a|^p b^q. Nesting and the same index at all larger degrees
prove stabilization already at p+q-1. In particular t=2 gives degree
2h-1 for all four normal reflection states at p=q=h.

## Root controls and the original pullback

For the root control f=g=M, the polynomial
c_N(z)=(r+s z)^N satisfies b^N c_N(a/b)=1. The pair
(c_N,-M c_N) satisfies both contacts exactly and has image (1,-M).
The root at the same integer M therefore survives every asserted index
and stabilization identity.

For normal constants and M in {1,7}, take
A=a(1-2M)+2Mbz and B=-Mbz. The rational function -B/A is regular
at both zero and infinity, with respective values 0 and 1/2. Its two
formal expansions make B+Af and B+Ag identically zero. At z=a/b,
(A,B)=(a,-Ma), so the same positive integer M is still an exact root.
Clearing by b^N or dividing the evaluated gcd preserves that root.

The original affine pullback in the claim has determinant
3^S 2^(T-d). Applying an integral full-rank map multiplies a lattice's
index by its absolute determinant. This proves the stated original-image
formula. It gives no bound on the lattice's positive price or on an
escaping nonroot class.
