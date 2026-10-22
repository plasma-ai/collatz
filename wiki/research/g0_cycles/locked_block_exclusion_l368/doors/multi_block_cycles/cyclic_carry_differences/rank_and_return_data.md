---
name: research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/rank_and_return_data
title: "Global rank data with exact affine returns"
desc: |
  An unrestricted cycle has a rank permutation equal to a rotation
  composed with its actual carry-order permutation. Full excursion
  labels, cylinders and first-return inequalities survive induction;
  neither rank nor height is bounded by this representation.
tags: []
sources: []
created: 2026-10-20T11:37:31Z
updated: 2026-10-20T11:37:31Z
---

# Global rank data with exact affine returns

**Standing.** Elementary author-recorded construction by Plasma AI.
This page supplies the complete data on which the
[cyclic differences](_index.md) operate. It supplies no uniform rank,
height bound, or cycle exclusion.

## Global normalization

Suppose a nontrivial minimal positive odd cycle exists. Choose a power
of two \(M\) with \(2\le M<\min x<2M\). Write

\[
 x=2^{b(x)}z(x),\qquad M\le z(x)<2M,\quad b(x)\ge0,
 \qquad H_x=3z(x)+2^{-b(x)}.
\]

Distinct odd integers have distinct normalized mantissas. Also distinct
cycle points have distinct \(H_x\): equality would make their odd
Syracuse images equal, contradicting injectivity on the cycle.

For \(x'=(3x+1)/2^e\), put \(c=e+b(x')-b(x)\). Then

\[
 z(x')=H_x/2^c,\qquad c\in\{1,2\}.
\]

Indeed the odd endpoints give

\[
 \begin{split}
 M+2^{-b}&\le z\le2M-2^{-b},\\
 3M+4\,2^{-b}&\le H_x\le6M-2\,2^{-b}.
 \end{split}
\]

Only division by 2 or 4 can put \(H_x\) into \([M,2M)\).
Every \(c=1\) image is above \(3M/2\), and every \(c=2\)
image is below it. The boundary \(H_x=4M\) cannot occur: its
normalized image would be \(M\), impossible for an odd point above 1.

Rank the source mantissas by \(j=0,\ldots,K-1\). Let \(\tau(j)\)
be the rank of \(H_x\) at source rank \(j\), and let \(t\) count
the \(c=2\) arrows. Since the image point set is the same cycle,
the actual rank permutation is

\[
 \pi(j)=\tau(j)+t\pmod K.                                    \tag{1}
\]

To see this, sort the \(H_x\). Their upper \(t\) values wrap to the
lower image band; the other values keep their order above them.
The cycle makes \(\pi\) transitive. It does not make \(\tau\) the
identity or imply \(\gcd(t,K)=1\).

Along temporal order the full exponent and carry data remain

\[
 \begin{split}
 e_i&=c_i+b_i-b_{i+1},\qquad A=K+t,\\
 \rho(e)&=2^{b_0}\sum_{i<K}3^{K-1-i}2^{C_i-b_i},
 \qquad C_i=\sum_{h<i}c_h .
 \end{split}                                                  \tag{2}
\]

This construction supplies no uniform bound on the number of ranks,
maximum height, or number of carry-order inversions. Equation (2)
keeps the height coefficients; it does not import L368's smooth
adjacent-swap difference.

## What a local inversion transports

Suppose \(b(y)=b(x)+d\), \(d\ge1\), and \(z(x)<z(y)\).
Write \(y=2^d x+q\), with \(q>0\) odd. Its order is inverted
by \(H\) exactly when

\[
 s=2^d-1-3q>0.
\]

Here \(0<s<2^d\), \(s\) is even, and \(d\ge3\). If
\(e_x=v_2(3x+1)\) and \(e_y=v_2(3y+1)\), then

\[
 \begin{split}
 3y+1&=2^d(3x+1)-s,\\
 e_y&=v_2(s)<d,\\
 y'&=2^{d+e_x-e_y}x'-s/2^{e_y}.
 \end{split}                                                  \tag{3}
\]

The valuation assertion follows since the first term has valuation
at least \(d+1\). The aligned exponent in the last line is not
automatically the next normalized height difference.

A fixed local height gap does not control the next one. For every
even \(N\ge4\), set

\[
 M=16,\quad x=(31\,2^N-1)/3,\quad y=8x+1.
\]

These are positive odd integers, and

\[
 e_x=N,\quad e_y=2,\quad q=1,\quad s=4,\quad
 x'=31,\quad y'=31\,2^{N+1}-1.
\]

Their source heights are \(N-1,N+2\), so the gap is 3; their
target heights are \(0,N+1\). The source mantissas increase,
their \(H\) values decrease, and the target mantissas have the
opposite order. All four points remain above \(M\).

Post-mortem: a carry of fixed size 4 can transport an arbitrarily
large valuation at the other endpoint. A local inversion count or
height-gap decrease loses that cost. These are integer paths, not
asserted pairs on a nontrivial complete cycle; a cycle-specific
amortized theorem would need an additional argument.

## Exact first-return domains

For a positive exponent word \(v\) of length \(k\), sum \(a\)
and carry \(r\), its affine map is

\[
 F_v(x)=(3^k x+r)/2^a.
\]

The exact entrance cylinder is

\[
 x\equiv (2^a-r)(3^k)^{-1}\pmod{2^{a+1}}.                    \tag{4}
\]

It makes the final affine value odd integral. It also forces every
prescribed intermediate exponent to be exact: a negative 2-adic
valuation strictly decreases at every subsequent step and cannot
reach that final integer, while an even intermediate integer
would make its successor nonintegral.

For a first return to \(B=[M,8M)\), retain (4), the source and
target height intervals, and

\[
 F_u(x)\notin B
 \quad\text{for every nonempty proper prefix }u\text{ of }v.
                                                                  \tag{5}
\]

These are exact rational inequalities. The normalized return is

\[
 z'=\frac{3^k z+2^{-b}r}{2^{a+b'-b}}.
\]

Its denominator exponent need not be 1 or 2. Any real interval
description must split the components of (5) and still keep the
integer residue cylinder.

The first-return counterexample from
[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/three_band_rank_rotation|the
three-band induction boundary]] has the following complete labels:

| Start | First-return path at \(M=4\) | Word | \((k,a,r)\) | Cylinder |
| --- | --- | --- | --- | --- |
| 23 | \(23,35,53,5\) | \((1,1,5)\) | \((3,7,19)\) | \(23\bmod256\) |
| 25 | \(25,19\) | \((2)\) | \((1,2,1)\) | \(1\bmod8\) |
| 27 | \(27,41,31\) | \((1,2)\) | \((2,3,5)\) | \(11\bmod16\) |

Their normalized outputs have rank sequence \((1,0,2)\), with two
cyclic descents. The extra control \(11\mapsto17\mapsto13\)
has the same \((1,2)\) cylinder as 27, but already returns at 17.
The composite affine label and endpoint cylinder alone therefore
do not determine first return.

Finally, ordinary concatenation has

\[
 (k,a,r)_{uv}=
 (k_u+k_v,\ a_u+a_v,\ 3^{k_v}r_u+2^{a_u}r_v).
\]

Deleting a displayed return vertex by this rule preserves total
\(K,A,\rho\). It reduces the drawing's arrow count, while retaining
the full expanded carry. Neither this contraction nor (1) supplies
the uniform arithmetic complexity needed by the unrestricted target.
