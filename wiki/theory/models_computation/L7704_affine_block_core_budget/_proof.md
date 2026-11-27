---
name: theory/models_computation/L7704_affine_block_core_budget/_proof
title: "Displacement identity and finite ternary presentation"
desc: "Exact integer division gives the block rank; a finite family of carry coordinates computes it in base three."
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T08:54:53Z
---

# Displacement identity and finite ternary presentation

***

Write \(F(n)=(An+C)/B\) and \(D(n)=(A-B)n+C\). If \(y=F(n)\),
then

\[
 BD(y)=(A-B)(An+C)+BC=A((A-B)n+C)=AD(n).
\]

Since \(B=2^k\) is coprime to three, nonzero \(D(n)\) gives
\(v_3(D(y))=a+v_3(D(n))\). Taking absolute values and removing these
powers of three yields \(B K(y)=K(n)\). Both cores are positive
integers. In particular \(B\mid K(n)\), with no congruence approximation.

The coefficients start at \((A,B,C)=(1,1,0)\). An even symbol doubles
\(B\); an odd symbol replaces \(A,C\) by \(3A,3C+B\) and then doubles
\(B\). Consequently an expanding word has at least one odd symbol and
\(C>0\), so \(D(n)>0\) on all positive inputs. A strictly decreasing
positive integer rank precludes infinitely many repetitions of that
fixed word. It gives no uniform bound over different starts.

For completeness, final integrality retains all parity guards. Induct
on the last symbol. For an even last step, integrality of \(F(n)\)
makes the preceding affine value an even integer. For an odd last
step, its last numerator is \(3P+B'\), where \(P/B'\) is the preceding
value and \(B'\) is a power of two. Divisibility by \(2B'\) first
forces \(B'\mid P\), then forces \(P/B'\) odd. Repeating backwards
proves all parities. The separate halt guard is still necessary.
The rank identity is asserted only on legal positive paths.

## Finite affine coordinates

Fix \(p>0\), \(c\ge0\), and \(H=\max(p,c)\). For every
\(0\le j\le H\), use the coordinates

\[
 X_j(n)=pn+j,\quad U_j(n)=\operatorname{core}_3(X_j(n)),\quad
 R_j(n)=2^{v_3(X_j(n))}U_j(n),\quad B_j(n)=v_3(X_j(n)).
\]

Also use \(D_j=X_j-U_j\), \(E_j=X_j-R_j\), the ordinary input \(n\),
and a constant one. All these coordinates are nonnegative integers.
For \(d\in\{0,1,2\}\), if \(pd+j\) is divisible by three, put
\(j'=(pd+j)/3\). Then \(0\le j'\le H\), and

\[
\begin{split}
 U_j(3n+d)&=U_{j'}(n),&
 R_j(3n+d)&=2R_{j'}(n),&
 B_j(3n+d)&=1+B_{j'}(n),\\
 D_j(3n+d)&=2X_{j'}(n)+D_{j'}(n),&
 E_j(3n+d)&=X_{j'}(n)+2E_{j'}(n).
\end{split}
\]

If \(pd+j\) is not divisible by three, both \(U_j\) and \(R_j\)
become \(3pn+pd+j\); \(B_j,D_j,E_j\) become zero.
Finally \(X_j(3n+d)=3pn+pd+j\) and the ordinary input becomes
\(3n+d\). Thus each appended trit acts by one fixed finite
nonnegative integral affine matrix. The leading seeds are the
coordinate values at one and two. Selecting \(U_c\) gives the required
core. In particular an expanding block uses \(p=A-B>0,c=C\).
No claim about the presentation of the absolute value of a contracting
displacement is needed.

## Composition and controls

If \((A,B,C)\) is followed by \((D,E,F)\), the exact composite is
\((DA,EB,DC+BF)\). Hence \(O\) followed by \(Q\) has displacement
\(11n+29\), while \(Q\) followed by \(O\) has displacement \(11n+38\).
The path \(9\to14\to17\) spends the composite core from \(128\) to \(8\).
A repeated primitive label does not replenish that composite budget.

For the native \(3x-1\) cycle \(5\to7\to10\to5\), the coefficients
are \((9,8,-5)\) and \(D(5)=0\). For the \(5x+1\) cycle through
13, they are \((125,128,39)\) and \(D(13)=0\). The general identity
\(BD(y)=AD(n)\) remains true, but a positive displacement core does
not exist at those cycle points. The target-specific positive offset
makes \(D>0\) for expanding target blocks; it does not settle
compatibility between different blocks or all contracting blocks.
