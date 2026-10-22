---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/large_gcd_families
title: "Primitive words with two coefficient values and almost full gcd"
desc: |
  A primitive positive rational family with K<A<2K, normalized carrier
  spread 1, bounded real witness coordinates, and log2(g)=A-O(sqrt A).
  Its denominator has O(sqrt A) bits but is not 1. Every nonparallel
  relation modulo the original gcd has at least quadratic determinant cost.
tags: []
sources: []
created: 2026-10-20T19:32:10Z
updated: 2026-10-20T19:32:10Z
---

# Primitive words with two coefficient values and almost full gcd

***

This author-recorded construction by Plasma AI is filed as
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725]].
It tests the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|proposed
moment-compression estimate]]. It disproves an extension of that estimate
to primitive positive rational words with small coefficient support and
subexponential rational denominator. It does **not** refute the estimate on the
unknown integral complement. No word constructed here is integral.

In particular, this control uses the original
\(g=\gcd(2^A-3^K,\rho)\), rather than a normalized modulus or an arbitrary
factor renamed as \(g\).

## The two-period decoration

Take coprime integers \(p,q\ge8\), and put
\[
 d=2pq,\qquad K=3d,\qquad A=5d,\qquad X=32,\qquad Y=27.
\]
For \(0\le j<d\), define
\[
 b_j=
 \begin{cases}
  1,&j\text{ is even and }p\mid j/2,\\
  1,&j\text{ is odd and }q\mid(j-1)/2,\\
  0,&\text{otherwise}.
 \end{cases}
\]
Read the indices cyclically, so \(b_d=b_0=1\). Concatenate the \(d\)
three-letter blocks
\[
                         (2,\ 1,\ 2+b_{j+1}-b_j).              \tag{1}
\]
Every letter is 1, 2, or 3, and the telescoping decoration gives the
displayed \(K,A\). Thus
\[
 K<A<2K,\qquad \Delta=X^d-Y^d>0.
\]

The word is primitive. First the decoration has least period \(d\).
An odd period would exchange even and odd positions, which have
respectively \(q\) and \(p\) marked positions. These counts differ,
since coprime \(p,q\ge8\) cannot be equal. An even period \(2h\)
would force both \(p\mid h\) and \(q\mid h\), hence \(d\mid2h\).

The decoration is nonconstant, so some block ends with a 3.
Every 3 is in the last position of a block; a period of the word
must therefore be a multiple \(3h\) of 3. Periodicity of the last
letters says that \(b_{j+h}-b_j\) is constant in \(j\).
Its sum over \(j\) is zero, so the constant is zero. The least-period
statement for \(b\) now forces \(d\mid h\).

## Exact numerator and a divisor of the original gcd

The undecorated block \((2,1,2)\) has numerator 29 and conductor 5.
At the start of block \(j\), the prefix height in (1) is
\[
                         E_{3j}=5j+b_j-1.
\]
Therefore
\[
 \rho=\frac{29}{2}
       \sum_{j=0}^{d-1}2^{b_j}X^jY^{d-1-j}.                    \tag{2}
\]
This is an integer because it is the original word numerator.
Since \(b_j\in\{0,1\}\), one has \(2^{b_j}=1+b_j\).
Writing \(F_\ell=X^\ell-Y^\ell\), the three geometric sums in (2)
give
\[
 \frac{\rho}{\Delta}
 =\frac{29}{2}\left(
       \frac15+\frac{Y^{2p-1}}{F_{2p}}
                +\frac{XY^{2q-2}}{F_{2q}}\right).               \tag{3}
\]
The sums over even marked positions have step \(2p\); those over odd
marked positions have step \(2q\). This is why both denominators occur.

Because \(X,Y\) are coprime,
\[
 \gcd(F_i,F_j)=F_{\gcd(i,j)}.
\]
For completeness, subtracting \(X^{i-j}F_j\) from \(F_i\), when
\(i>j\), gives \(Y^jF_{i-j}\). The factors \(F_j,Y\) are coprime,
so the Euclidean algorithm on the exponents proves the formula.
In particular
\[
 F_2=295,\qquad
 L=\operatorname{lcm}(F_{2p},F_{2q})
   =\frac{F_{2p}F_{2q}}{295},\qquad L\mid F_d.
\]
Put \(G=F_d/L\). Each of the three geometric sums before division
by \(\Delta\) is divisible by \(G\): their denominators are
5, \(F_{2p}\), and \(F_{2q}\), all divisors of \(L\).
The number \(G\) is odd, so the factor \(1/2\) in (2) causes no loss.
Consequently
\[
             G\mid g=\gcd(\Delta,\rho),\qquad
             q_w=\Delta/g\le L.                              \tag{4}
\]
This retains all prime powers. Equality \(g=G\) is not asserted.

## These are rational controls, not integral cycles

Formula (3) is strictly larger than \(29/10\). Its two additional
terms decrease as \(p\) and \(q\) increase, so their sum is at most
the value at \(p=q=8\). At that endpoint, factor \(F_{16}\) to obtain
\[
 \frac{\rho}{\Delta}
 \le \frac{29}{10}\left(
  1+\frac{Y^{14}}{\sum_{i=0}^{7}X^{2i}Y^{14-2i}}\right)<3.     \tag{5}
\]
For the strict comparison,
\[
 \sum_{i=0}^{7}(X/Y)^{2i}
   >\sum_{i=0}^{7}(7/5)^i>29,
\]
since \(X^2/Y^2=1024/729>7/5\). These are exact rational
inequalities. Thus
\[
                         29/10<\rho/\Delta<3,
\]
so \(q_w>1\). Positivity and a short description of the denominator
have not supplied original integrality.

## The complete carrier still has only two coefficient values

In the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/moment_compression|balanced
basis]], \(f_\ell=\lfloor5\ell/3\rfloor\).
The three prefixes inside block \(j\) are
\[
 5j+b_j-1,\qquad 5j+b_j+1,\qquad 5j+b_j+2.
\]
Adding \(f_{K-1-i}\) to the prefix at position \(i\) gives
\(5d+b_j-3\) at all three positions of that block.
After removing the common minimum, the normalized exponents are
exactly \(b_j\), each repeated three times in reverse block order.
Hence
\[
 W=1,\qquad S_m=\{0,1,\ldots,m\},\qquad R_m=m+1.               \tag{6}
\]
No torsion component was discarded: the carrier rank is \(K=3d\),
and its torsion coordinate has order \(d=\gcd(K,A)\).

The real witness is bounded as well. Its cyclic weights have
\(R=2^{5/3}>19/6\), since \(32>(19/6)^3\). The bound (4) of
the balanced-moment calculation, with \(W=1\), yields
\[
                    -24<(\gamma_*)_i<0
                    \quad\text{for every coordinate}.        \tag{7}
\]
All pure degree-\(m\) moments therefore have magnitude less than
\(24^m\), independently of \(p,q\). Their least common denominator
is \(q_w^m\), not 1.

## Quantitative obstruction at the whole original modulus

For these parameters, \(F_d>X^d/2\), because
\((27/32)^6<1/2\) and \(d\ge2\cdot8\cdot9\). Also
\[
 L<\frac{2^{10(p+q)}}{295}.
\]
Equation (4) implies the convenient strict bounds
\[
 \log_2 g>A-10(p+q)-1,\qquad
 \log_2 q_w<10(p+q)-\log_2 295.                    \tag{8}
\]
Taking \(p=n,q=n+1\), \(n\ge8\), gives
\[
 A=10n(n+1),\qquad
 \log_2 g>A-10(2n+1)-1,\qquad
 \log_2 q_w<10(2n+1)-\log_2 295.                  \tag{9}
\]
Thus \(\log_2 g=A-O(\sqrt A)\) and
\(\log_2 q_w=O(\sqrt A)\), with the displayed effective constants.
The width \(H=2^A/\Delta\) is less than 2.

Suppose a binomial relation modulo this original \(g\) has
\[
 2^u3^v=\sigma,\qquad \sigma\in\{1,-1\},\qquad
 \tau=|Av+Ku|>0.
\]
Together with \((A,-K)\), its doubled exponent vector gives a
relation lattice of index \(2\tau\). The elementary square-collision
argument for the group generated by 2 and 3 gives
\[
             g<6^{\lfloor\sqrt{2\tau}\rfloor}
               <2^{3\sqrt{2\tau}}.
\]
Combining with (9) proves
\[
                 \tau>
                 \frac{(A-10(2n+1)-1)^2}{18}.                  \tag{10}
\]
The factor 2 covers the negative sign. A positive-sign relation admits
the stronger undoubled index, but (10) suffices.

Therefore no uniform \(C A^{2-\delta}\) bound, with
\(C,\delta>0\), holds for this family. Likewise the proposed determinant
estimate with \(m=\lceil\sqrt A\rceil\) and
height \(O((Am+m^3)\log(2A(1+H)))\) cannot extend to it:
its divisibility would force \(\log g=O(\sqrt A\log A)\),
contrary to (9).

## What the failure changes

The attempted repair after coefficient compression was to control its
rational inverse by a small real height and a subexponential denominator.
This family passes both conditions while retaining almost all of the
original conductor in \(g\). Primitivity does not remove its large
common geometric factors: the two different periodic decorations
combine into a primitive word.

The failed inference is therefore specific. Small \(R_m\), bounded
real moment coordinates, and small \(\log q_w\) cannot furnish the
required gcd bound. A repair must distinguish the exact value \(q_w=1\).
The negative integral control separately requires the positive sign.
No conclusion is drawn about a theorem with both of those hypotheses,
and no new exception is subtracted from the integral complement.

The exact checker reconstructs the literal words, their original
numerators and gcds, their primitivity, the coefficient spread, the
geometric formula, the denominator bound, and (5) on the documented
finite sample. The all-parameter conclusions above rest on the proofs,
not on extrapolation of that sample.
