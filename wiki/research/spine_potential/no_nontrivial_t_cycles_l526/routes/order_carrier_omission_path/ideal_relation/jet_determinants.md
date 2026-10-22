---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/jet_determinants
title: "Two exact jet determinant tests"
desc: |
  Scalar powered jets retain gcd multiplicity but charge it back in
  height. Full bivariate jets have a Jacobian-power determinant that
  need not be divisible by the original gcd, even at the attained
  integral minus control.
tags: []
sources: []
created: 2026-10-20T19:32:10Z
updated: 2026-10-20T19:32:10Z
---

# Two exact jet determinant tests

***

These author-recorded calculations by Plasma AI test two auxiliary
constructions for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|whole-conductor
estimate]]. The identities are exact. Neither determinant has the
combination of arithmetic multiplicity and improved height that the
estimate requires.

## Scalar powers retain the old height charge

Put
\[
 F(Z)=Z^K-2^A,\qquad
 P(Z)=\sum_{j<K}2^{E_j}Z^{K-1-j}.
\]
Then \(F(3)=-\Delta\), \(P(3)=\rho\), and
\[
                    (Z-3,F,P)=(Z-3,g)
                    \quad\text{in }\mathbb Z[Z].               \tag{1}
\]
Evaluation at 3 proves the identity, using integer Bezout for
\(F(3),P(3)\).

For \(m\ge1\), form the \(m\) by \(m\) matrix whose column \(j\),
\(0\le j<m\), is the Hasse jet of \(F^{m-j}P^j\) at 3 through
order \(m-1\). Its determinant is
\[
 D_m^{\rm sc}
 =F(3)^m\bigl(F(3)P'(3)-F'(3)P(3)\bigr)^{m(m-1)/2}.             \tag{2}
\]
To prove it, work with truncated series over \(\mathbb Q\).
The columns are \(F^m(P/F)^j\). Multiplication of all columns
by \(F^m\) contributes \(F(3)^{m^2}\).
Translation of \(P/F\) by its constant term is triangular with
determinant 1; substitution into the powers of a series with zero
constant term then contributes
\(((P/F)'(3))^{m(m-1)/2}\). Equation (2) follows.
Here \(F(3)\ne0\).

Let \(\nu_m=m(m+1)/2\). Since \(g\) divides both \(F(3)\) and
\(P(3)\), it divides the bracket in (2), and \(g^{\nu_m}\mid D_m^{\rm sc}\).
However, when the bracket is nonzero the exact logarithmic height is
\[
 m\log|F(3)|
 +\frac{m(m-1)}2
       \log|F(3)P'(3)-F'(3)P(3)|.                 \tag{3}
\]
The repeated bracket has the same quadratic charge as the arithmetic
multiplicity. Its smallness is not established by increasing \(m\).
If it vanishes, the determinant is zero and yields no upper bound for \(g\).

The failure concerns this construction and its proposed automatic saving.
It is not a lower bound for every possible auxiliary determinant.
To reopen it, one needs a new smallness theorem for the displayed
bracket, or a different construction with a proved saving.

## Keeping both variables does not preserve the multiplicity automatically

The attempted replacement uses
\[
 F(X,Y)=X^A-Y^K,\qquad
 P(X,Y)=\sum_{j<K}X^{E_j}Y^{K-1-j}.
\]
Both values at \((2,3)\) are divisible by the original \(g\).
For \(m\ge1\), index rows and columns by
\(\alpha=(i,j)\) with \(i+j\le m\), ordered by total degree and
then by the first coordinate. Column \((a,b)\) is the full Hasse
jet of \(F^aP^b\) at \((2,3)\) through total degree \(m\).
The dimension is \(N=(m+1)(m+2)/2\).

If \(\mathcal J=F_XP_Y-F_YP_X\), the exact determinant is
\[
                         D_m^{\rm bi}
                         =\mathcal J(2,3)^{\binom{m+2}{3}}.    \tag{4}
\]
Subtracting the constant values from \(F,P\) is an integer triangular
column change with determinant 1. For the resulting zero-constant
series, composition on truncated jets is block triangular by degree.
Its degree-\(r\) diagonal block is degree-\(r\) substitution by the
two by two Jacobian matrix. That block has determinant
\((\det\mathcal J_{\rm mat})^{r(r+1)/2}\), by counting the two
eigenvalue exponents, or by a polynomial identity. Summing the
exponents over \(1\le r\le m\) proves (4), including the singular
case.

The constant values divisible by \(g\) have disappeared from (4).
In fact, at the two main nontrivial controls:

| Word | Original \(g\) | \(\mathcal J(2,3)\) | \(\gcd(g,\mathcal J(2,3))\) |
| --- | --- | --- | --- |
| \((1,1,1,2,1,4)\) | 5 | 5204962 | 1 |
| \((1,1,1,2,1,1,4)\) | 139 | 49175813 | 1 |

The second word has an integral carrier witness and
\(\Delta=-139\). Thus even integrality does not make this full jet
determinant divisible by \(g\) in a sign-neutral argument.
The near-trivial rational family has \(g=1\), so arithmetic
divisibility there is vacuous. At \((2)\), \(P=1\), the Jacobian
vanishes, and the full jet determinant is zero. Repeated trivial
words are nonprimitive controls; for \((2)^5\) the Jacobian is
2733500 and its gcd with \(g=781\) is 781.

One can retain powers of \(g\) by omitting some columns and selecting
lower-order derivative rows, as in the scalar construction. That
selection needs its own nonvanishing and height proof. The full
two-variable jet array does not supply them.

**Post-mortem.** Keeping both variables restores a second formal
direction but also restores its first derivatives. At a nonsingular
common zero modulo a prime, the full jet substitution is invertible,
so vanishing constant terms do not force determinant divisibility.
The replacement fails at the arithmetic-transfer step, before a
height estimate. Retrying it requires an explicit selection that
retains the desired multiplicity, with a quantitative cancellation
that avoids the scalar height charge. No such selection is established
here; a generic full jet array is not the missing certificate.
