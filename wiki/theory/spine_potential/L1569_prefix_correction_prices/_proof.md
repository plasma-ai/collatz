---
name: theory/spine_potential/L1569_prefix_correction_prices/_proof
desc: A leading coefficient fixes the literal odd conductor; rational corrections retain a complete coefficient bill, and evaluated corrections lose the binary admission information.
tags: []
sources: []
created: 2026-10-29T10:22:00Z
updated: 2026-10-29T10:41:37Z
---

# theory/spine_potential/L1569_prefix_correction_prices/_proof

This proves [[theory/spine_potential/L1569_prefix_correction_prices/_index|L1569]]
at author standing. Put \(c=p-q\), \(\beta=q/p\), \(t=2^n\),
and \(W=\beta^t\), with integer \(n\geq0\), where \(q\) is a positive power of two and
\(p>q\) is odd. All denominators used modulo powers of \(q\) are odd.

## The retained certificate

Let \(r_j=(-1)^{\operatorname{popcount}(j\mathbin{\&}(j\!\gg\!1))}\),
\(R(X)=\sum r_jX^j\), \(S(X)=R(-X)\), and \(F=(1,R,S)^T\).
The matrix \(A(X)\) has rows \((1,0,0),(0,1,X),(0,1,-X)\).
The formal identity and its iteration are

\[
F(X)=A(X)F(X^2),\qquad
F(X)=A_n(X)F(X^t),\qquad
A_n(X)=\prod_{j=0}^{n-1}A(X^{2^j}).
\]

Every entry of \(A_n\) has degree at most \(t-1\), and at \(\beta\)
its real row norm is at most \(p/c\). The rows retained from
[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_proof|L1568's certificate]]
are

\[
\begin{aligned}
P_0(X)&=(-2-2X^2,\ 1-X^3,\ 1+X^3),\\
P_1(X)&=(-2-2X^2+8X^3,\ 2-X-X^2-2X^3,\ -X+X^2).
\end{aligned}
\]

Their contacts with \(F(X)\) are respectively at least 12 and 11,
and their coefficient one-norms are 8 and 20. Their cross product
\(C=P_0\times P_1\) has degree six in every component, with

\[
C_0(X)=-2+2X^2+2X^4+2X^6.
\]

For an integer \(y\), define

\[
h_y(X)=(p(2y+1),c,0)A_n(X).
\]

Its first component is constant and
\(\|h_y(\beta)\|_1\leq2p(|y|+1)\).
The source functional corresponding to a pair \((u,v)\) is

\[
\Delta_y(u,v)
=\det\bigl(vh_y(\beta)+(cu,0,0),P_0(W),P_1(W)\bigr).
\tag{1}
\]

It is linear in \((u,v)\). Its coefficient of \(u\) is
\(cC_0(W)\ne0\). To see this without a real approximation,
clear the denominator in \(-1+W^2+W^4+W^6\). The resulting numerator
is coprime to every prime dividing \(p\), because its leading term
is \(q^{6t}\). Thus it cannot vanish.

## Exact conductor of the literal prefix

Take signs \(s_0,\ldots,s_{N-1}\) and write

\[
E(X)=\sum_{j<N}(s_j-r_j)X^j,\qquad L=\deg E\geq t.
\]

Before specialization, its minor is the integer polynomial

\[
G(X)=h_y(X)\cdot C(X^t)+cE(X)C_0(X^t).
\tag{2}
\]

The first summand has degree at most \(7t-1\). The second has
degree \(L+6t\geq7t\), with leading coefficient \(\pm4c\), since
the last nonzero defect is \(\pm2\). No other term has that degree.
The leading coefficient is coprime to \(p\).

For an integer polynomial of degree \(d\) with leading coefficient
coprime to \(p\), evaluation at \(q/p\) has exact reduced denominator
\(p^d\): after multiplying by \(p^d\), reduction modulo any prime
dividing \(p\) leaves its nonzero leading term. Applying this to (2)
proves that \(\Delta_y(E(\beta),1)\) is nonzero and has exact
denominator \(p^{L+6t}\). No positivity or smallness condition on
\(W\) is needed for this assertion.

If the signs come from the integer chain
\(q y_{j+1}=p y_j+c(1+s_j)/2\), the complete bank identity is

\[
p(2y_0+1)+c\sum_{j<N}s_j\beta^j
 =p\beta^N(2y_N+1).
\tag{3}
\]

For \(N\geq11t\), the first-column replacement by \(F(W)\) in
the determinant gives divisibility by \(q^{11t}\): each replaced
entry has that binary divisibility, and the replacement matrix has
determinant \(F_0(W)=1\). Clearing an odd denominator preserves it.
Also \(|cE(\beta)|\leq2p\), so the corrected source norm is at most
\(4p(|y_0|+1)\). The two other row norms multiply to 160. Hence

\[
q^{11t}\leq640(|y_0|+1)p^{L+6t+1}.
\tag{4}
\]

For a last defect at \(L=11t-1\), the actual odd conductor is
\(p^{17t-1}\), and (4) pays \(p^{17t}\). The proposed saving by
ordinary fraction reduction is therefore unavailable for this literal
minor. This does not forbid a different representative.

## Rational-function corrections

Let \(A,B\in\mathbb Z[X]\), \(B\ne0\), satisfy
\(A-BE\in X^N\mathbb Z[X]\). No unit condition on \(B(0)\) is needed:
we multiply the source row by \(B(\beta)\), rather than divide the
contact equation by it. Define

\[
H=\|A\|_1+\|B\|_1,\qquad
d=\max(\deg A,\deg B+t-1),\qquad D=d+6t,
\]

where \(\deg0=-\infty\). The row
\(B(\beta)h_{y_0}(\beta)+(cA(\beta),0,0)\) has denominator dividing
\(p^d\), norm at most \(2p(|y_0|+1)H\), and contact at least \(N\)
after (3). Therefore, if its minor is nonzero,

\[
q^{11t}\leq320(|y_0|+1)H p^{D+1}.
\tag{5}
\]

The degree price improves on a literal prefix. For \(N=11t\), ordinary
linear algebra supplies a nonzero contact pair with
\(\deg A\leq6t-1\) and \(\deg B\leq5t\): there are \(11t+1\)
coefficients and \(11t\) contact equations. Such a pair has \(B\ne0\),
since an \(A\) alone of degree below \(N\) cannot have contact \(N\).
Its bound (5) has the sufficient price \(320(|y_0|+1)H p^{12t}\).
This degree guarantee cannot itself yield an asymptotic contradiction,
because \(q^{11t}<p^{12t}\), even before coefficient height is paid.
Nor does dimension counting ensure this particular pair has nonzero
minor. The full contact module has basis \((X^N,0),(E,1)\), with
determinant \(X^N\): every contact pair is
\(((A-BE)/X^N)(X^N,0)+B(E,1)\).
Consequently every basis over \(\mathbb Q[X]\) has determinant a
nonzero constant times \(X^N\). It specializes invertibly at \(\beta\)
and supplies a nonzero choice, but its more expensive row must then
also be priced.

This is a limitation of the stated sufficient estimate, not a lower
bound on every approximation. Lower degrees, exact content, favorable
source selection or a different transport could improve it. For example,
a single defect at \(N-1\) admits \((A,B)=(0,X)\); its success reflects
the preceding structured prefix.

## Compressing the evaluated residue

Set \(M=q^{11t}\). For any integer \(y\), with no orbit assumed, form

\[
\rho_y=-\frac{p(2y+1)}c-\sum_{j<11t}r_j\beta^j\pmod M,
\qquad
\Lambda_y=\{(A,B)\in\mathbb Z^2:A\equiv B\rho_y\pmod M\}.
\tag{6}
\]

This lattice has basis \((M,0),(\rho_y,1)\), hence determinant \(M\).
For every pair in it, the corresponding source expression

\[
B\bigl(p(2y+1)+cR(\beta)\bigr)+cA
\]

is divisible by \(M\) in \(\mathbb Z_2\). The source row has odd
denominator at most \(p^{t-1}\), so the same determinant argument
proves, whenever \(\Delta_y(A,B)\ne0\),

\[
M\leq320(|y|+1)(|A|+|B|)p^{7t}.
\tag{7}
\]

Because the functional (1) is nonzero and a lattice basis spans
\(\mathbb Q^2\), at least one of its two rows has nonzero minor.
Thus nonvanishing can be selected, but the selected row's full height
is indispensable. Even a hypothetical useful-row upper bound
\(O(\sqrt M)\) would leave the insufficient exponential comparison
\(q^{11/2}>p^7\), impossible for \(q<p\). This is not a lower
bound on the optimum height; especially short rows remain possible.

The precise information loss in (6) matters. Whenever a binary chain
through \(11t\) does exist, (3) gives

\[
E(\beta)\equiv\rho_{y_0}\pmod M.
\tag{8}
\]

The evaluated residue is consequently determined by \(y_0,p,q,t\)
and the reference sequence alone. Neither (6) nor (7) requires the
digits to be admissible. For example, \(y=1\) fails even the first
binary step for each of \((p,q)=(9,8),(243,128),(2187,2048)\), but
its lattice and height bill exist at every scale. Therefore a
compression argument using only (6) has discarded the original
alphabet condition. Recovering that condition means retaining the
allowed polynomial coefficients or supplying another source-dependent
arithmetic input. Lattice reduction alone does not do so.

## First tests, controls and remaining gap

The exact tests use \(t=2,4,8\) for formal corrections and
\(t=2,4,8,16\) for evaluated corrections, at all four ratios
\(3/2,9/8,243/128,2187/2048\). They retain dense sign reversal,+a single final defect, deterministic random prefixes, a constant word,
and digits of the genuine positive \(3/2\) ceiling orbit from 1.
For the other ratios these patterns use separately constructed finite
integer cylinder representatives; those representatives are not one
infinite positive source. The evaluated test additionally retains the
fixed negative integer \(y=-1\) with all digits one and the three
inadmissible positive sources above.

There are 60 exact literal-conductor checks and 120 rational-function
minor checks. In the dense, random, ceiling and constant panels, the
two shifted basis degrees at the displayed scales are \(6t-1,6t\).
Their complete clearing degrees are \(12t-1,12t\); coefficient
heights are retained separately. These are finite profiles, not an
all-order claim. The 80 evaluated-lattice panels have no zero displayed
minor; only the single-final-defect cases at the three native ratios
have a positive exponential comparison before the original-source
factor. There are also 12 inadmissible-source panels. None claims an
optimal height or a cofinal occurrence theorem.

The generic \(3x-1\) and \(5x+1\) controls receive no exclusion:
their cycles have no supplied acquisition of the structured source or
an underpriced useful row. The positive \(3/2\) ceiling control and
the negative fixed control survive the complete prices explicitly.
One ordinary integer must remain fixed in any limiting contradiction;
varying cylinder representatives and arbitrary 2-adic sources cannot
replace it.

The repaired compiler now has an exact failure point: rational
description alone does not supply a source-useful row whose whole
height beats its contact. The retained digit constraint, source value
and coefficient cost must act together. This proof neither establishes
that missing acquisition nor rules out exceptional constructions that
supply it.
