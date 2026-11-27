---
name: theory/g2_divergence/L4340_fixed_span_genuine_hankel_banks/_proof
title: Cofinal fixed-span genuine Hankel banks — proof
desc: |
  Exact argument, full coefficient accounting and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Cofinal fixed-span genuine Hankel banks — proof

***

## Cofinal invertible parity blocks

For a binary sequence \(\epsilon_t\), write \(D_r(t)\) for the determinant
over \(\mathbb F_2\) of its r by r consecutive Hankel block, and \(D_0=1\).
Desnanot--Jacobi gives

\[
 D_r(t)D_r(t+2)-D_r(t+1)^2=D_{r+1}(t)D_{r-1}(t+2).
\]

Suppose a fixed-order determinant eventually vanishes. Descend in r until
\(D_{r+1}\) eventually vanishes while \(D_r\) has arbitrarily late nonzero
values. A sufficiently late nonzero central \(D_r\) forces both neighboring
values nonzero, and repeated propagation makes the tail nonzero. The
invertible r-block uniquely determines a length-r linear recurrence; the
zero next determinant extends that recurrence by one step. Uniqueness on
overlapping invertible blocks makes its coefficients constant on the tail.
Such a recurrence over a finite field is eventually periodic. The r=0
endpoint is the eventually zero sequence. Thus a non-eventually-periodic
binary sequence has cofinally many nonsingular blocks of every fixed order.

An ordinary integral shortcut orbit with eventually periodic parity is
eventually periodic. Over a parity period of length l its map is
\((az+b)/2^l\), a odd. Its fixed point \(b/(2^l-a)\) has odd denominator.
Unless the orbit equals it, the difference from it has 2-adic valuation
decreasing by l on each repetition. Integer states cannot have eventually
negative valuations relative to an odd-denominator fixed point. Hence the
difference is zero. Under divergence the parity sequence is therefore not
eventually periodic, proving the cofinal occurrence used next.

## A prescribed first failure

Put \(n=R+1\) and \(S=n+1\). Choose T with the integer state matrix

\[
 Z=(z_{T+t+j})_{0\le j,t<S},\qquad \delta=\det Z
\]

of odd determinant. Put \(b=(z_{T+S+j})_{0\le j<S}\), and use weighted
coefficient coordinates \(w_t=2^{S-t}v_t\), for \(0\le t\le S\).
Their actual original price is \(B(v)=\sum_t2^{S-t}|v_t|\), and

\[
 F_j(z)=2^{T+S+j}\sum_t v_t z_{T+t+j}.
\]

Define

\[
 G=(-\operatorname{adj}(Z)b,\delta),\qquad
 U=(\operatorname{adj}(Z)e_n,0),\qquad F=G+U.
\]

The normalized evaluations of G are zero for j=0,...,n. Those of U are
\(\delta e_n\). Hence F first fails at J=n, with exact evaluated valuation
\(L=T+S+n=T+2R+3\). Its last coefficient is odd. Every other original
coefficient is even, and each prefix leading coefficient is odd. Therefore
the leading coordinate, and thus the full numerical content, is odd at
every shift. F is an initial genuine source root and has precisely the same
primitive evaluation valuation L. G has an odd leading coordinate and zero
evaluation at J, so it is a nonzero source-zero row. These two outputs are
independent.

## The full image index, with its odd part

Retain the entire saturated kernel

\[
 K=\ker_{\mathbb Z}(z_{T+t+j})_{0\le j<n,\ 0\le t\le S}.
\]

It has rank two. Let eta be the gcd of normalized next evaluations
\(\sum_t v_tz_{T+t+n}\) on K. Let lambda be the positive leading
coordinate of the image of a primitive generator of their zero line.
Both are odd: the constructed next evaluation is odd, and G has an odd
leading coordinate on that line. The image map is injective since its two
constructed outputs are independent.

The unimodular output change \((A,B)\mapsto(A,Az+B)\) identifies the
image with an extension of \(2^L\eta\mathbb Z\) by
\(\lambda\mathbb Z\). Its complete index is therefore
\(2^L\eta\lambda\). If \(\Delta(C)\) is the gcd of the maximal minors
of the n-row constraint matrix C, then

\[
 \eta=\frac{\Delta(C\text{ with the next row})}{\Delta(C)}.
\]

This follows by completing a saturated kernel basis to unimodular
coordinates, or by the same exact image-index calculation. The dyadic
Smith valuations are 0 and L. Neither odd invariant is set to one.

## Price and the missing gain

For any genuine nonzero row in this kernel, let g be its full content,
\(C_L=E_L/a_L\), and

\[
 Q=\frac{2^{v_2(F(z)/g)}}{\|F/g\|_1},\quad
 \Gamma=\frac{B(a_L+E_L)}{\|F\|_1},\quad
 \mathrm{extra}=v_2(F(z)/g)-L.
\]

The exact identity is

\[
 Q=\frac{z+C_L}{1+C_L}\,
       \frac{2^{\mathrm{extra}}g\Gamma}{Bz_L}.
\]

There is no extra span deduction: the original powers of two are already
paid in B. For the constructed F, extra=0. Cofactor bounds give only
\(B=O_R(z_T^{R+2})\) in the ternary positive map, not useful gain.

The finite evidence reconstructs 57 full rank-two banks and their complete
indices. Its 171 price, zero and quality searches include 31 capped cases,
which are incumbents only. The occurrence proof works for odd p and either
sign; the quinary tests retain their shifted integer lattice. No step makes
the mask starts pd. The fixed positive integer is used in excluding an
infinite periodic parity shadow; an arbitrary 2-adic orbit would not suffice.
