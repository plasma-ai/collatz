---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/conductor_local_integrality
title: "Integrality at every conductor prime still loses denominator one"
desc: |
  A primitive positive two-period family has coprime original gcd and
  reduced denominator, bounded balanced witness coordinates, and almost
  full conductor. It is integral at every conductor prime at every
  precision, yet its reduced denominator exceeds 1. Its gcd admits no
  relation of subquadratic determinant, by (13), and exceeds the bound
  the small-determinant certificate would give. Global integrality
  cannot be replaced by this localization.
tags: []
sources: []
created: 2026-10-21T04:45:00Z
updated: 2026-11-25T14:15:46Z
---

# Integrality at every conductor prime still loses denominator one

***

**Standing and scope.** This is an author-recorded argument by Plasma AI.
It tests the conductor-local replacement in the
[divided polynomial attempt](integer_valued_carrier.md).
The family below consists of actual primitive positive exponent words
and their rational unit-forcing candidates. It has \(q_w>1\), so it
contains no member of the original integral complement.
It refutes a specified relaxation of that complement, not an estimate
that retains global denominator one.

The additional property proved here is
\[
       \gcd(g,q_w)=1,\qquad
       g=\gcd(2^A-3^K,\rho),\qquad q_w=(2^A-3^K)/g.           \tag{1}
\]
Thus the complete lift is integral at **every** prime dividing the
original gcd, while it is not globally integral. No factor of \(g\)
has been omitted or substituted.

## A two-period specialization with coprime denominators

For \(n\ge1\), set
\[
 r=8^n,\qquad s=9^n,\qquad d=2rs,\qquad
 K=6rs,\qquad A=10rs.
\]
Define \(b_j\in\{0,1\}\), \(0\le j<d\), by marking the even
positions \(j=2i\) with \(r\mid i\), and the odd positions
\(j=2i+1\) with \(s\mid i\). Indices are cyclic.
Concatenate the blocks
\[
                         (2,1,2+b_{j+1}-b_j).               \tag{2}
\]
The [two-period construction](large_gcd_families.md) proves,
for arbitrary coprime \(r,s\ge8\), that this word is primitive,
all letters are positive, and its original numerator satisfies
\[
 \Delta=32^{2rs}-27^{2rs}>0,\qquad
 x_0=\frac{\rho}{\Delta}
  =\frac{29}{2}\left(
    \frac15+\frac{27^{2r-1}}{F_r}
            +\frac{32\,27^{2s-2}}{F_s}\right),               \tag{3}
\]
where
\[
 F_j=32^{2j}-27^{2j},\qquad F_1=295,\qquad
 L=\frac{F_rF_s}{295}\mid\Delta.
\]
The numerator is the literal numerator of (2), not a chosen multiple
of a desired modulus.

For clarity, primitivity keeps the ordered word in this specialization.
An odd period of the decoration would exchange the even and odd
marked sets of sizes \(s\) and \(r\), which differ. An even period
\(2h\) would require both \(r\mid h\) and \(s\mid h\).
The word contains a 3, all such letters occupying the third
position in a block. A word period must therefore be \(3h\);
periodicity of its last letters makes \(b_{j+h}-b_j\) constant.
Its sum is zero, so the constant is zero and \(d\mid h\).
This proves the stated full period.

The same geometric-sum calculation gives
\[
 29/10<x_0<3,\qquad q_w>1,\qquad q_w\mid L.                  \tag{4}
\]
The last divisibility also follows directly: the denominator in
(3) divides \(2L\), it divides the odd integer \(\Delta\),
and \(L\mid\Delta\). The strict interval in (4) is the
proved bound for \(r,s\ge8\) on the linked construction.

Here the denominator is more precise:
\[
              q_w=L/c\quad\hbox{for some }c\mid295.          \tag{5}
\]
Moreover
\[
                         \gcd(L,\Delta/L)=1.                \tag{6}
\]
Together these imply (1).

To prove (6), write \(U=32^2\), \(V=27^2\), so \(F_j=U^j-V^j\).
Every prime dividing any \(F_j\) is different from 2 and 3.
The Euclidean difference-of-powers identity gives
\(\gcd(F_r,F_s)=F_1=5\cdot59\).
If an odd prime \(\ell\mid U^a-V^a\) does not divide \(b\), then
\[
 \frac{U^{ab}-V^{ab}}{U^a-V^a}
     \equiv bV^{a(b-1)}\ne0\pmod\ell.                         \tag{7}
\]
The multipliers \(r\) and \(s\) have only the primes 2 and 3.
Thus a prime dividing \(F_r\) has the same valuation in
\(F_{rs}\) as in \(F_r\), and likewise for \(F_s\).
At 5 and 59 all three valuations are exactly one, by (7) applied
to \(F_1\). Therefore the valuation of \(\Delta\) at every
prime of \(L\) equals its valuation in \(L\), proving (6).

For (5), put \(a=Lx_0\in\mathbb Z\). Formula (3) gives
\[
 2a=29\left(
  L/5+27^{2r-1}F_s/295
      +32\,27^{2s-2}F_r/295\right).                          \tag{8}
\]
Let \(\ell\mid F_r\) with \(\ell\notin\{5,59,29\}\).
Only the middle term in (8) survives modulo \(\ell\), and it
is nonzero. Hence \(\ell\nmid a\).
For \(\ell\mid F_s\) outside those three primes, only the last
term survives, with the same conclusion.

The possible prime 29 is absent from \(L\).
The ratio \(U/V\bmod29\) is 24, of order 7:
\(24^7=1\bmod29\) and \(24\ne1\bmod29\).
Since neither \(8^n\) nor \(9^n\) is divisible by 7,
neither \(F_r\) nor \(F_s\) is divisible by 29.
Thus \(\gcd(a,L)\mid295\), proving (5).
Each prime of 295 occurs in \(L\) only once, so
\(\gcd(c,L/c)=1\).
Finally
\[
                 g=(\Delta/L)c,\qquad q_w=L/c
\]
and (6) prove \(\gcd(g,q_w)=1\), with every prime-power
valuation retained.

## Exact local integrality and quantitative size

In the complete balanced basis, the normalized coefficient exponents
are \(b_j\), each repeated three times in reverse block order.
The [balanced witness formula](moment_compression.md) therefore gives
\[
  W=1,\qquad \operatorname{den}(\gamma_*)=q_w,\qquad
                     -24<(\gamma_*)_i<0.                   \tag{9}
\]
These are full rank-\(K\) statements, including the torsion
coordinate of order \(d=\gcd(K,A)\).
The rational orbit satisfies every exact equation
\[
                     2^{e_i}x_{i+1}=3x_i+1.
\]
Each state has the same reduced denominator \(q_w\);
its numerator is odd, and \(q_w\) is coprime to 6.
Equation (1) consequently makes every state and every coefficient
of \(\gamma_*\) integral in \(\mathbb Z_{(p)}\) for every \(p\mid g\).
They belong to the semilocal ring
\[
 \mathbb Z_{(g)}=\{a/b\in\mathbb Q:\gcd(b,g)=1\},
 \qquad \gamma_*\in\mathcal O\otimes\mathbb Z_{(g)}.          \tag{10}
\]
This is actual integrality in the full localized algebra.
It is not just integrality in a projected residue field.

The original conductor is still almost full. The elementary
geometric bounds give
\[
 \Delta>2^{A-1},\qquad
 L<2^{10(r+s)}/295,\qquad
 \log_2g>A-10(r+s)-1,\qquad
 \log_2q_w<10(r+s)-\log_2 295.                               \tag{11}
\]
Here \(H=2^A/\Delta<2\).
If \(\theta=\log9/\log72<1\), then
\(r+s\le2(A/10)^\theta\), so
\[
                  \log_2g=A-O(A^\theta),\qquad
                  \log_2q_w=O(A^\theta).                   \tag{12}
\]
All constants needed in these asymptotic statements are already
explicit in (11). No estimate of an unknown integer cycle is used.

## No short relation modulo the family's gcd

For a signed relation modulo this original \(g\), put
\[
       2^u3^v=\sigma,\qquad \sigma\in\{1,-1\},\qquad
       N=|Av+Ku|>0.
\]
The elementary relation-lattice argument on the
[large-gcd page](large_gcd_families.md) gives
\[
        N>\frac{(A-10(r+s)-1)^2}{18}.                        \tag{13}
\]
Thus no uniform effective subquadratic exponent determinant can
hold on these locally integral rational words.
The factor 2 in that lattice argument retains the negative sign.

The weaker three-quarter margin also fails, for every \(n\ge2\).
The [margin consumer](integral_splitting.md) applies to any
\(g>1\) dividing a positive \(\Delta\): if \(0<N\le AK\), then
\[
                       \log_2g<(A+N/K)/2+1.
\]
For \(N\le3AK/4\), this is less than \(7A/8+1\).
Equation (11) contradicts it whenever
\[
                         A>80(r+s)+16.                     \tag{14}
\]
At \(n=2\) the two sides are 51840 and 11616. Increasing \(n\)
multiplies \(A\) by 72 and increases \(r+s\) by at most a
factor 9, so (14) persists.
This excludes every target-margin relation, not merely a
bounded search for exponent pairs.

The same family defeats extending the proposed small determinant
certificate to this localization: that certificate at
auxiliary degree \(\lceil\sqrt A\rceil\), with \(H<2\),
would give \(\log g=O(\sqrt A\log A)\), contradicting (12).
These elementary counterbounds require neither L328 nor a
published period floor.

These bounds do not separate the family from the integral domain.
Each holds for any modulus of this size. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin|relation-margin
page]] proves that no primitive integral word other than \((2)\) has
a relation with the three-quarter margin modulo its gcd either,
exactly below \(A=2048\) and on qualified L328 beyond. What separates
the family from the integral domain is its reduced denominator
\(q_w>1\) in (1).

## Arbitrarily high conductor precision does not repair the relaxation

Every integer \(g^m\), \(m\ge1\), is coprime to \(q_w\).
If \(x_i=a_i/q_w\), choose the positive odd representative
\(t_m\) of \(q_w^{-1}\bmod g^m\), and put
\[
                  X_i=t_ma_i,\qquad c_m=t_mq_w.
\]
Then \(X_i\) are positive odd integers and
\[
        2^{e_i}X_{i+1}=3X_i+c_m,\qquad
        c_m>1,\qquad c_m=1\pmod{g^m}.                        \tag{15}
\]
Thus these integer lifts satisfy the unit-forcing equations to
every prescribed finite original-conductor precision.
They are exact cycles with forcing \(c_m\), not with forcing 1.
Their sizes can grow with \(g^m\); no bounded-height statement
about the integer lifts is claimed.
The bounded rational states themselves satisfy the unit equations
exactly in (10).

Equation (15) does not say that every finite congruence test is
useless. A test at a prime dividing the omitted denominator, or
one using global integer size or nonvanishing, can distinguish
the rational states. It shows that increasing only the precision
at the original-conductor primes does not restore global
denominator one in this proposed extension.

## Consequence for the attack

The [marked divided polynomial calculation](integer_valued_carrier.md)
can be performed on (10) at every original conductor prime.
Its existence and local integrality therefore do not distinguish
these words from the global-integrality premise it was meant to use.
The exact unit equations, sign, word primitivity, all components,
spread one and bounded real coordinates are also present.
What is absent is precisely global membership in \(\mathcal O\).

**Post-mortem.** A conductor-local method can retain the whole modulus
and every prime-power layer and still discard the decisive integrality
condition. The failure here is loss at primes outside the conductor,
not loss of a conductor factor. The appropriate replacement is a
globally integral nonzero certificate with a proved height saving,
or another operation genuinely using that global condition.
The characteristic-polynomial construction on the linked page
does use it, but its exact norm formula retains the whole height
charge. Neither calculation supplies a new integral-cycle exclusion,
an easier replacement for the hardest link, or exhaustion of all
global approaches.

The [exact evidence](evidence/_index.md) reconstructs the literal
members \(n=1,2\), including \(K=31104,A=51840\) in the second,
and checks original gcds, full denominators, all witness coordinates
and the strict margin comparison. It checks (15) at precisions
1, 2 and 3. The infinite-family and all-precision conclusions
use the displayed proofs, not an extrapolation from those checks.
