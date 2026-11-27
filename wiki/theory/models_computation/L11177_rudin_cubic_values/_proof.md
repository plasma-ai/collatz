---
name: theory/models_computation/L11177_rudin_cubic_values/_proof
title: "Cubic Rudin values: proof"
desc: "Three propagated relation multiples and an exact order-180 basis retain every denominator degree and bound the 2-adic value."
tags: []
sources: []
created: 2026-10-29T09:08:58Z
updated: 2026-10-29T09:08:58Z
---

# Cubic Rudin values: proof

The argument uses the exact [integer certificate](evidence/_index.md)
and elementary rational determinant bounds. It uses no external lifting
or regular-singular theorem. All analytic evaluations in the conclusion
are in Q_2; the same rational determinant is bounded separately over R.

## Statement and full argument

Let R,S be the integer formal Rudin series with R(0)=S(0)=1 and

```text
R(X)=R(X^2)+X S(X^2),
S(X)=R(X^2)-X S(X^2).                               (M1)
```

Their coefficients are1 or-1. Put beta=q/p with p odd, q a power of2,
0<q<p, a=v2(q). For every nonzero integer polynomial P(U,V) of total
degree at most3, write H=||P||_1. Define C as the product of the largest
twelve numbers in the following list:

```text
88589133772,77247624104,84336236436,103346264616,
111401063652,95910780084,100237641828,106185952608,
118990427376,108579931838608,197325697277776,
220775071840586,223280268276612,234807083161672,
360735051316772.
```

The resulting exact constant is

```text
C=125110743590438054476567530594814350072229970960215396764713490807022943740318120270341261767791259306075884276138188911562312432381986537182984402894848.
```

For t=2^k, k>=0, the certificate proves

```text
(q^180/p^155)^t > C H^3/(p-q)^11
  => v2(P(R(beta),S(beta))) < 180*a*t.              (M2)
```

All values in this statement are the 2-adic evaluations. The same rational
determinant is bounded separately in the real absolute value; the real
and 2-adic values of P are not equated. The condition q^180>p^155 holds
for (p,q)=(243,128),(9,8),(2187,2048). Letting k increase therefore
also proves that none of these fixed values has a nonzero polynomial
relation of total degree at most3. This does not prove algebraic
independence in unbounded degree.

## The exact balanced certificate

Use the15 monomials U^i V^j with i+j<=4, ordered by total degree and
then decreasing i. Let F(X) be their evaluations at R(X),S(X), with
first component1. There is a15 by15 integer polynomial matrix B(X)
whose entries have degree at most12, each row satisfies

```text
B_i(X).F(X)=0 modX^180,
```

and whose determinant is c X^180 with

```text
c=-2791798148654141999028333142782696484823587004818760477251545486483617057615079576559752403462196457257227767879139875778812927201549675643778629632.
```

The row coefficient norms are the15 numbers defining C above. An exact
reconstructing procedure forms the180 contact equations on the195
coefficients, computes their saturated integer kernel and reduces its
15 rows. The resulting rows are checked directly against all180
coefficient equations. Evaluating their polynomial matrix at1 gives c.
The determinant identity needs no interpolation guess: replacing its
first column by the product with F makes every entry in that column
divisible by X^180. The first entry of F is1, so this column operation
does not change the determinant. Its degree is at most15*12=180;
the nonzero determinant at1 therefore proves the asserted monomial
identity. Lattice reduction asserts no separate mathematical estimate.

The explicit matrix is retained in evidence/assets/basis.json. The checker
in evidence/main.py directly verifies its contacts, degree ceiling and
nonzero determinant; it does not replay the search that found it. The finite
calculation does not assert a similar basis for larger monomial sets or
arbitrary order.

## Three relation rows and a nonzero determinant

Iterate (M1) k times, obtaining

```text
[R(beta),S(beta)]^T = A_k(beta)*[R(beta^t),S(beta^t)]^T,
A_k(X)=product_(j=0)^(k-1) [[1,X^(2^j)],[1,-X^(2^j)]].
```

Every entry of A_k(X) has degree at most t-1. The matrix A_k(beta)
is invertible over Q because each factor has nonzero determinant
-2 beta^(2^j). For real beta in(0,1), its maximum absolute row sum obeys

```text
||A_k(beta)||_infinity
 <= product_(j<k)(1+beta^(2^j))
 = (1-beta^t)/(1-beta) <= p/(p-q).                  (M3)
```

Apply the induced substitution on all monomials of total degree at most4.
The three coefficient rows of P, U P, V P have ranks3 over Q: a linear
dependence would give (c0+c1 U+c2 V)P=0 in Q[U,V], a domain. The
induced substitution is invertible and preserves their rank. Denote the
three propagated rows by h0,h1,h2. Their total polynomial degrees in
the entries of A_k are at most3,4,4. Consequently their coefficient
denominator exponents at beta have sum at most11(t-1), and their
real row norms have product at most

```text
H^3*(p/(p-q))^11.                                 (M4)
```

Because B(beta^t) is invertible, twelve of its fifteen rows complete
h0,h1,h2 to a nonzero rational determinant Delta. This completion is
valid for every nonzero P; no particular useful cofactor is assumed.
Every selected approximant row has degree at most12, so

```text
Delta in p^(-(155t-11))*Z,
|Delta| <= C H^3*(p/(p-q))^11.                     (M5)
```

The exponent is 12*12*t+(3+4+4)(t-1)=155t-11. The real determinant
bound follows from the product of the row L1 norms, by the determinant
expansion or Hadamard's inequality followed by L2<=L1. There is no
unpaid endpoint or growing coefficient in these three rows: their full
integer coefficient norm is H, and their propagated degrees3,4,4 are
all charged.

Suppose v2(P(R(beta),S(beta)))>=180*a*t, allowing infinity for zero.
The values of R(beta),S(beta) are 2-adic integers. Thus the evaluations
of P,U P,V P all have at least this valuation. Replace the first column
of the completed determinant by its product with F(beta^t). Its first
three entries are these three values, while every other entry has
valuation at least180*a*t by the exact approximant contact. The other
columns lie in Z_(2). Hence

```text
v2(Delta)>=180*a*t.
```

The nonzero integer p^(155t-11) Delta has real absolute value at least
q^(180t), whereas (M5) bounds it above by
C H^3 p^(155t)/(p-q)^11. This contradicts the strict inequality in
(M2), proving the claimed bound. In particular the argument treats
large finite valuation and exact vanishing by the same estimate.

## What the multiple repair changes

A crude full-basis argument with M functions, balanced order w and
row degrees about w/M, uses M-1 approximant rows to complete one
relation. Its leading degree budget is (1-1/M)w. The strict threshold
q^M>p^(M-1) allows at most M=8,18,117 at the three ratios, respectively.
Thus its direct ten-monomial cubic version misses the243/128 threshold.
This is only a barrier to that unweighted single-relation degree budget.

The three multiples P,U P,V P replace three approximant rows. The
degree-four monomial space has M=15, so only twelve approximant rows
are needed. The tested w=180 and row degree12 pay the additional
propagation degrees and meet the required strict threshold. This is an
explicit repair outside the single-relation degree budget, not a denial
of the dimension calculation.

A general construction would use all monomial multiples of an unknown
degree-D relation up to an auxiliary total degree D+L. Their rank is
r=(L+1)(L+2)/2, and their total propagated degree is
rD+L(L+1)(L+2)/3. If an appropriate full integer approximant basis is
available, the same completion uses M-r rows instead of M-1, where
M=(D+L+1)(D+L+2)/2. **[GAP M1]** The necessary balanced contacts,
their complete height and constants uniformly in growing D,L are not
proved. The successful D=3,L=1 certificate is the first test of this
mechanism, not a theorem for all complexities.

**[GAP M2]** An arbitrary ordinary Collatz source has no supplied Rudin
automatic encoding. A fixed-degree estimate on these specific analytic
functions does not acquire arbitrary H1 tapes, a full growing reset
system, mixed-source stabilization, paid re-entry or universal occurrence
of primitive useful forms. Original coefficients, content and nonunit
endpoints must enter H through a separate proved source chart. Neither
gap is declared strictly weaker than the whole target.

The3/2 control fails q^180>p^155; the corresponding linear and quadratic
thresholds fail there too. The exact3x-1 cycles at5,17 have shortcut
periods3,11, and the5x+1 cycles at13,17 have period7. The retained
control check finds a mismatch within180 digits at every phase, against
both Rudin tapes and their complements. Thus these exact cycles fail
the fixed-tape hypothesis; arbitrary periodic words cannot be substituted
in the functional equations. No control orbit is excluded. The proof
itself uses integer polynomial coefficients and a
nonzero rational determinant, not the integrality of an original orbit.
That original-source integrality belongs precisely in the still missing
acquisition and complete coefficient ledger.
