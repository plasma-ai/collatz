---
name: theory/g0_cycles/L2955_affine_context_lattice/_proof
desc: "A forcing-augmented affine lattice reaches the exact ordinary-context ceiling with every index charged."
tags: []
sources: []
created: 2026-10-27T16:20:00Z
updated: 2026-10-27T16:20:00Z
---

# theory/g0_cycles/L2955_affine_context_lattice/_proof

***

## The exact affine lattice of a context

Fix integers \(r\) and \(\Delta>0\). A rational affine function
\(f(m)=am+b\) is integral on \(r+\Delta\mathbb Z\) exactly when
\(ar+b\) and \(a\Delta\) are integers. Thus the full lattice is

\[
 \mathcal I(r,\Delta)
 =\{t+s(m-r)/\Delta:s,t\in\mathbb Z\}.
\]

Let \(J\) be a nonempty compact real interval. If \(r+\Delta n\in J\),
every integral-valued function with \(|f|<1\) throughout \(J\) must vanish
there. Those affine functions lie on a one-dimensional line, so two cannot
be independent. If the class misses \(J\), the interval lies strictly
between consecutive class points \(u,u+\Delta\). The functions
\((m-u)/\Delta\) and \((m-u)/\Delta-1\) are independent and both have
absolute value below one on \(J\). This proves the equivalence, including
its strict endpoints. In particular, arbitrarily small covolume
\(1/\Delta\) alone says nothing about the second successive minimum.

## The declared two-sided window

Use the literal exponent list `L2171` in the cyclic-minor evidence module
`minor_windows.py`, zero-based phase numbers, and designated value
\(m=x_{252}\). The context contains relative rows \(-10\) through 88:
98 successive exponents, with all 99 labels in one ordinary path. Cyclic
indices specify the fixture; an ordinary realization need only be an open
path with that literal window. The unit forcing is \(c=1\).

The two input forms and their integrality consume
[[theory/g0_cycles/L2952_two_sided_context_certificates/_index|L2952's
finite-prefix divisibility]]. Write

\[
 M_1=2^{12}3^{17},\quad M_2=2^{11}3^9,\quad
 Z_1=L_1/M_1,\quad Z_2=L_2/M_2,
\]

where the row/coefficient pairs of \(L_1\) are
\((25,-57),(259,20),(265,-8),(271,45)\), and those of \(L_2\) are
\((252,-483985422),(253,598815343),(255,-109667682),(259,-5162239)\).
Every row lies in the declared window, using the cyclic representative
of phase 25. Both normalized forms are integral on every ordinary
realization of that window. Their affine expressions are

\[
 Z_1(m)=\frac{-2808119272316465277694532824400506044627m
                  -3128087168442506768605184226239139459987}{2^{104}M_1},
 \qquad
 Z_2(m)=\frac{2129739m-989020149}{256M_2}.
\]

The exact row algebra is replayed by the evidence. No actual rational
label is assumed integral in obtaining these ordinary-context implications.

## One form and an optimal independent pair

Put \(U=7Z_1+9Z_2\), \(V=4Z_1+5Z_2\). The basis determinant is \(-1\),
so this change loses no index. With

\[
 a=123670531008739872796730743754103569,\quad
 b=-4241357618556541814345650536236676249263,\quad
 d=4905598995193968586193556443905879179264,
\]

one has \(U=(am+b)/d\). Its root is nonintegral, and direct endpoint
comparison gives \(|U|<1\) for integers \(1\le m\le73962\). The raw
numerator is \(7L_1+118098L_2\), divided by \(M_1\); its coefficients
are exactly

| phase | coefficient |
| --- | ---: |
| 25 | -399 |
| 252 | -57157710367356 |
| 253 | 70718894377614 |
| 255 | -12951533908836 |
| 259 | -609650101282 |
| 265 | -56 |
| 271 | 315 |

For two independent functions in the original integer span, the optimal
strict interval starting at one is \([1,H_*)\), where

\[
 H_*=rac{637282570953597729454471849913950184935}
              {18490347199815764475210615016122841}.
\]

Both \(U,V\) are short for every \(1\le m<H_*\). They cannot vanish
simultaneously because their coefficient determinant is nonzero.
Completeness of this optimum does not rely on an arbitrary coefficient box.
Let \(E\) be the endpoint matrix at 1 and \(H_0=34465\), with columns
\(Z_1,Z_2\). Inverting it proves that every eligible \(uZ_1+vZ_2\) obeys

\[
 |u|<\frac{28122551267494469347022783207440384}
                {3426484021950171591122573587109097}<9,\qquad
 |v|<\frac{3688115188766810595738339380210345969099}
                {354271035997472141149345128318383757024}<11.
\]

Exact enumeration of the resulting 357 integer pairs leaves just
\(\pm(7,9)\) and \(\pm(4,5)\) as nonzero short functions. An independent
pair must use both directions, whose smaller strict endpoint is \(H_*\).
Every function short on a longer interval is also short at \(H_0\).
The retained computation enumerates these proved finite bounds with exact
fractions, so the optimum holds for unbounded integer basis coefficients.

## Full class and the forcing generator

If the past translation and exponent sum are \(C_p,E_p\), and those of
the future are \(C_f,F\), exact ordinary labels satisfy

\[
 m\equiv C_p2^{-E_p}\pmod{3^{10}},\qquad
 m\equiv(2^F-C_f)3^{-88}\pmod{2^{F+1}}.
\]

The extra dyadic bit enforces an odd last label. The preceding rows are
then integral and odd by backward substitution. Chinese remaindering gives

\[
 r=3639550989010292687592927908168966960575,\qquad
 \Delta=9811197990387937172387112887811758358528.
\]

These are the full modulus and least positive designated label, not a
fixed-precision approximation. In coordinates \((t,1)\), where
\(m=r+\Delta t\), the two forms have matrix

\[
 \begin{pmatrix}
 -2568010308474133770182471718701880242&-952626220279354616284678663808549159\\
  2024823691259601792985640390935707648& 751126322729928459770749819915577244
 \end{pmatrix}.
\]

Its determinant has absolute value
\(I=246706849580412354560825298271854984\); the gcd of all entries is
one. Thus its Smith invariants are \((1,I)\). The slope-coordinate gcd
is two. Adjoin the integral constant from the actual forcing row
\(1=2^{e_{252}}x_{253}-3x_{252}\). The resulting lattice has index two
in \(\mathcal I(r,\Delta)\), with basis \(1,F_0\), where

\[
 T=\Delta/2=d,\qquad F_0(m)=(m-r)/T.
\]

The following exact Bezout expression proves that this basis is available:

\[
 F_0=uZ_1+vZ_2+w,\quad
 u=-445898149740146678935198505592292969,\quad
 v=-565516420024656105818953033380325277,\quad
 w=-54328743895570467037252640027366483.
\]

For a complete homogeneous coefficient charge, let \(c_{1,i},c_{2,i}\)
be the two coefficient lists above, zero off their supports. Then
\(F_0=\sum_i d_i x_i/M_1\), with

\[
 d_i=u c_{1,i}+13122v c_{2,i}
      -3M_1w\,\mathbf1_{i=252}
      +2^{e_{252}}M_1w\,\mathbf1_{i=253}.
\]

This exact formula specifies every coefficient; the checker expands it
and verifies that the largest has 162 bits. The phase-25 row, all 98
steps, \(M_1=528958107648\), and the original full index are charged.
This enlarged family consists of linear combinations of certified forms;
it is not asserted to be a single bare monomial minor.

Since \(0<r<T\), both \(F_0,F_0+1\) have absolute value below one for
all integers \(1\le m<r\). They are independent and differ by one.
At \(m=r\), exact substitution in every literal row produces positive
odd integers, with every other label strictly greater than \(r\).
The evidence checks all 98 valuations and this strict-minimum predicate.
Consequently \(r-1\) is the sharp local exclusion cap even with that
predicate. The rest of a cyclic source is not supplied by this open lift.

## Forcing, degrees and remaining scope

For the same word with odd forcing \(c\), all affine constants scale
by \(c\). The homogeneous expression is now
\(uZ_1+vZ_2+wc=(m-cr)/T\), and its companion differs by \(c\).
Literal clearing of a unit rational source by \(q\) multiplies both
functions by \(q\); every nonzero ordinary cleared value has norm at
least one. The raw degree is one. Dividing by \(c\) without a new
integrality proof would lose the forcing charge.

**Verification record.** Author argument plus exact finite arithmetic
for the specified fixture, optimality box and all indices. It consumes
L2952 at its author-recorded standing. No independent review is claimed.
A closed-source upper height below the relevant least ordinary lift, or
a different uniformly supplied context, remains unproved.
