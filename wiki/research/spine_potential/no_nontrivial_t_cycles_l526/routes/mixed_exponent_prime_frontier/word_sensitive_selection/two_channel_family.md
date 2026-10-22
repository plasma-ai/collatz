---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/two_channel_family
title: Two coefficient channels with a controlled residual
desc: |
  Legal equal-cell blocks realize two independent seam changes.
  Superposing two periodic channels and flipping one bit, or one
  bit in each channel, gives a uniform original-conductor exclusion.
  The number of changes inside the periodic channels is unrestricted.
tags: []
sources: []
created: 2026-10-20T19:33:33Z
updated: 2026-10-20T19:33:33Z
---

# Two coefficient channels with a controlled residual

**Standing.** Author-recorded construction and proof by Plasma AI.
This is a specified word family, not a classification of hypothetical
integer cycles.

## Four legal blocks

Take integers
\[
 k\ge3,\qquad k+2\le a<2k,\qquad \gcd(k,a)=1.
\]
Set \(E_i=\lfloor ai/k\rfloor\), \(0\le i\le k\).
The base block has letters \(E_{i+1}-E_i\), all 1 or 2.
There are unique \(i,j\in\{1,\ldots,k-1\}\) satisfying
\[
 ai\equiv k-1\pmod k,\qquad aj\equiv k-2\pmod k.
\]
Their discrepancies are
\[
 kE_i-ai=-(k-1),\qquad kE_j-aj=-(k-2).                    \tag{1}
\]
The letters immediately after both seams are 2:
their fractional prefix parts are \((k-1)/k\) and \((k-2)/k\),
and \(a\ge k+2\).

For \(x,y\in\{0,1\}\), raise prefix \(E_i\) by \(x\) and
prefix \(E_j\) by \(y\), leaving every other prefix fixed.
Call the resulting block \(B_{xy}\). Each raise subtracts at most
one from a following letter equal to 2, so all four blocks are
positive words of length \(k\) and sum \(a\), even if the two
seams are adjacent.

Their numerators are
\[
 \rho(B_{xy})=C+\alpha x+\beta y,\qquad
 \alpha=3^{k-1-i}2^{E_i},\quad
 \beta=3^{k-1-j}2^{E_j},\quad C=\rho(B_{00}).              \tag{2}
\]
The crucial transverse determinant is exactly
\[
 k(E_i-E_j)+a(j-i)=-1.                                  \tag{3}
\]
In particular \(\alpha\ne\beta\), and the four numerators in
(2) are distinct.

At \((k,a)=(3,5)\), this gives the particularly small table

| \((x,y)\) | Block | Numerator |
| --- | --- | ---: |
| \((0,0)\) | \((1,2,2)\) | 23 |
| \((1,0)\) | \((2,1,2)\) | 29 |
| \((0,1)\) | \((1,3,1)\) | 31 |
| \((1,1)\) | \((2,2,1)\) | 37 |

Here \(\alpha=6,\ \beta=8\), and
\(3(1-3)+5(1)=-1\).

## Arbitrary periodic channels and one or two flips

Choose coprime integers \(u,v\ge2\), put \(d=uv\), and choose
arbitrary binary sequences \(s_0,\ldots,s_{u-1}\) and
\(t_0,\ldots,t_{v-1}\).
The unmodified word has block \(B_{s_{b\bmod u},t_{b\bmod v}}\)
at position \(b\), for \(0\le b<d\).
Its coefficient decomposition is
\[
 C_b=(C+\alpha s_{b\bmod u})+\beta t_{b\bmod v}.
\]
Thus it has the two periodic parts required by the
[residual selector](periodic_residual.md).

Make either of these changes:

- Flip one bit in one channel at one block position.
- Flip one bit in the first channel at a position \(b\), and one
  bit in the second channel at a position \(b'\). The positions
  may agree; the two changed bits are different.

These operations always produce legal words because the four blocks
in (2) are legal. A flip contributes respectively
\(\pm\alpha\) or \(\pm\beta\) to that position's coefficient.
The first operation has a single residual monomial; the second has
two residual terms with \(J=-1\) in the selector.

**Exclusion.** Every word produced by either operation satisfies
\[
                 |2^{ad}-3^{kd}|\nmid\rho(w).             \tag{4}
\]
There is no bound on \(u,v,k,a\), the channel sequences, or the
positions of the flips.

For one flip, (4) follows immediately from \(G=1<H\).
For two flips, the selector proves
\[
 G<6^{\lfloor\sqrt{2d}\rfloor}.
\]
Let \(M=(u-1)(v-1)\). Since \(2^a\ge32\) and \(3^k\ge27\),
its size estimate gives \(H>27^M\).
For coprime \(u,v\ge2\), \(M\ge d/3\), and either \(d=6\)
or \(d\ge10\). If \(d=6\), then
\(\lfloor\sqrt{2d}\rfloor=3=3M/2\).
If \(d\ge10\), then
\[
 \frac{3M}{2}\ge\frac d2\ge\sqrt{2d}.
\]
Finally \(27^2>6^3\), so in both cases
\[
 H>27^M>6^{3M/2}\ge6^{\lfloor\sqrt{2d}\rfloor}>G.
\]
The whole-gcd inequality \(g\le(D/H)G<D\) proves (4).
No asymptotic cutoff or unclosed finite remainder occurs.

When \(2^a>3^k\), these are positive-corridor words:
\(K<A<2K\) and \(\Delta>0\). The argument also excludes its
specified negative-\(\Delta\) instances; it does not assert a
sign-blind exclusion of all words.

## Bound on every component

For \(X=2^a>Y=3^k\), put
\[
 Q=\frac{(X^u-Y^u)(X^v-Y^v)}{X-Y}.
\]
The exact remaining bounds are \(g\le Q\) for one flip and
\[
 \log g<
 \log Q+\lfloor\sqrt{2d}\rfloor\log6
 <a(u+v)\log2+\sqrt{2d}\log6                         \tag{5}
\]
for two flips.
Thus comparable \(u,v\) give a sublinear whole-gcd bound as
\(d\to\infty\). The proof makes no assumption that all the
unselected prime powers are small or disjoint from \(H\).

The channel patterns can change arbitrarily often; the hypothesis
is their two literal periods and the specified residual, not a
bounded number of exceptional circuits.
For general legal words the corresponding coefficient array need
not have this form. The construction supplies no reduction of
that unrestricted remainder.

## Comparison with the coefficient-width exclusion

There is a simpler exclusion for arbitrary nonconstant sequences of
these four blocks, even without periodic channels or a bound on
the number of changes. This comparison limits what the family
exclusion itself contributes to the unrestricted problem.

For distinct coprime positive \(X,Y\), put
\[
 S_d=\sum_{b<d}X^bY^{d-1-b},\qquad
 R=\sum_{b<d}C_bX^bY^{d-1-b},\qquad
 W=\max C_b-\min C_b.
\]
Suppose \(W>0\). Write \(R/S_d=n/t\) in lowest terms, with
\(t>0\). The number \(n/t\) lies between the smallest and largest
coefficient. Thus every coefficient of the nonzero polynomial
\[
                  \sum_{b<d}(tC_b-n)Z^b
\]
has absolute value at most \(tW\), and \(X/Y\) is a root.
After removing a power of \(Z\), the rational-root theorem says
that its nonzero constant coefficient is divisible by \(X\),
and its leading coefficient by \(Y\). Consequently
\[
              tW\ge\max(X,Y).                             \tag{6}
\]
In particular \(W<\max(X,Y)\) implies \(S_d\nmid R\).
Since \(S_d\mid |X^d-Y^d|\), this excludes integrality for the
original word. It also gives the whole-gcd estimate
\[
 \gcd(|X^d-Y^d|,R)
 \le |X^d-Y^d|\,\frac{W}{\max(X,Y)}.                        \tag{7}
\]
Indeed \(t=S_d/\gcd(S_d,R)\) divides the reduced denominator
of \(R/|X^d-Y^d|\).

For the floor-prefix blocks above, each seam increment is less
than \(\max(2^a,3^k)/3\). This follows directly from
\[
 3^{k-1-i}2^{\lfloor ai/k\rfloor}
 \le 3^{k-1}(2^a/3^k)^{i/k}.
\]
Hence \(W\le\alpha+\beta<2\max(2^a,3^k)/3\), so every
nonconstant sequence of these four blocks is excluded by (6).
A constant sequence is a repetition of one block.

For \(X>Y\), a further elementary necessary condition for a
nonconstant integral block cycle is \(W\ge X+Y\).
Choose an entrance into its minimum \(m\) from a larger integer,
and an entrance into its maximum \(M\) from a smaller integer.
The block equation \(Xx_{b+1}=Yx_b+C_b\) gives coefficients
at these two entrances bounded above and below by
\((X-Y)m-Y\) and \((X-Y)M+Y\), respectively.
Hence \(W\ge(X-Y)(M-m)+2Y\ge X+Y\).
Such entrances exist even when an extremal value repeats.
The five-channel alphabet on the
[complementary-selector page](complement_selector.md) has
\(W>X+Y\), so it is outside both simple width exclusions.

The periodic argument supplies the stronger quantitative bound
(5), with logarithmic size controlled by \(u+v+\sqrt{uv}\),
and exact valuations on its large divisor. Those arithmetic
conclusions do not follow from the constant-factor bound (7).
The coprime-cell
[terminal transfer](terminal_block_transfer.md) has its own
whole-conductor mismatch and source-qualified general-base
comparison. The four-block exclusion alone is not a reduction
of unrestricted integral words to a small residual.
