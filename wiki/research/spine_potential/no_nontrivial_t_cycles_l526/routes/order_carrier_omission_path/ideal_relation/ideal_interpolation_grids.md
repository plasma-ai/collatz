---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/ideal_interpolation_grids
title: "Integral interpolation grids in the original ideal"
desc: |
  Congruent carrier points give triangular conductor multiplicity.
  An affine grid has a nonzero normalized norm exactly equal to a
  conductor power. A nonlinear grid retains the marked lift but can
  lose factorial integrality; a scalar integer-valued repair retains
  its full conductor height charge. The required saving remains open.
tags: []
sources: []
created: 2026-10-21T06:35:00Z
updated: 2026-10-21T06:35:00Z
---

# Integral interpolation grids in the original ideal

***

**Standing and target.** This author-recorded argument by Plasma AI
attempts the nonzero certificate in the
[whole-conductor sketch](_index.md). It follows the failure of
[coordinate root forcing](coordinate_polynomial_saturation.md) by
keeping a determinant in the complete algebra before taking a scalar
value. The affine construction supplies integrality, nonvanishing and
the proposed triangular conductor multiplicity, but its exact size
pays the entire conductor charge. Two nonlinear variants below retain
the word and expose further division and height costs. None proves a
quantitative improvement on the original integral complement.

Use the complete rank-\(K\) carrier, \(h=3-\eta\),
\(N(h)=-\Delta\), and its normalized marked lift
\(\gamma=h^{-1}\beta_*\). Put
\[
 D=|\Delta|,\quad g=\gcd(\Delta,\rho),\quad q=D/g.
\]
On the positive integral target, \(q=1\), \(g=\Delta\),
\(\gamma\in\mathcal O\), and \(J=(h)\).
No field or integral-closure assertion is made. Multiplication by
\(h\) is injective on \(\mathcal O\) because its determinant is
nonzero. Every torsion component is retained.

The proposed estimate, before choosing the grid, is a nonzero integer
\(D_m\), with \(M=m(m+1)/2\), such that
\[
 g^M\mid D_m,\qquad
 \log|D_m|\le C(Am+m^3)\log(2A(1+H)),\qquad
 H=2^A/\Delta,\quad 2\le m\le\lceil\sqrt A\rceil,           \tag{1}
\]
for effective absolute \(C\). The known consumer would turn (1)
into an effective sublinear bound for \(\log g\), subject to
its qualified L328 comparison and finite remainder. The following
constructions do not establish (1).

## An integral grid and its exact nonzero norm

Choose \(m+1\) points in the same original quotient class,
\[
                    \alpha_i=\gamma+ih,\qquad 0\le i\le m.
\]
They are globally integral at \(q=1\), and all map to the image
of \(\gamma\) in \(\mathcal O/J\). The ordinary Vandermonde
identity, valid over any commutative ring, gives
\[
 V_m:=\det[\alpha_i^j]_{i,j=0}^{m}
       =h^M c_m,\qquad c_m=\prod_{j=1}^m j!.                \tag{2}
\]
For example, one may prove the identity as an integer polynomial
identity in independent variables and then substitute these elements.
No cancellation of a zero divisor is required.

The division by \(c_m\) really is integral here. The Newton entries
\[
 A_{ij}=\frac{\prod_{r=0}^{j-1}(\alpha_i-\alpha_r)}{j!}
                        =h^j\binom ij                        \tag{3}
\]
belong to \(\mathcal O\), including zero entries for \(i<j\).
Their triangular determinant is \(h^M\). Thus the actual certificate
is nonzero and
\[
                 D_m=N(V_m/c_m)=(-\Delta)^M.                 \tag{4}
\]
Its absolute value on the target is exactly \(g^M\).
The sign is \((-1)^M\) on positive cells; for negative cells it
changes according to the displayed formula. Formula (4) retains all
prime-power factors. It does not replace the original \(g\) by
\(D\) on a rational word.

The cost is explicit. The grid has \(m+1\) points; each determinant
is formed in rank \(K\), and the unnormalized scalar norm has
absolute value \(D^M c_m^K\). Normalizing removes the factorial
factor, leaving
\[
                             \log|D_m|=M\log D.              \tag{5}
\]
In the balanced basis \(\|h\|_1\le7\), and each complex
embedding of \(h\) has absolute value at most
\(3+2^{A/K}\le7\) when \(K<A\le2K\). The bound is strict
when \(A<2K\).
These small entry bounds do not replace the rank \(K\) in the
norm. On the qualified integral target \(\log g\) is linear in
\(A\). At \(m\) of order \(\sqrt A\), (5) has order
\(A^2\), whereas the desired upper estimate in (1) has order
\(A^{3/2}\log A\). Formula (4) supplies no saving to bridge
that gap. It is an identity on the unknown domain, not a claimed
counterexample to (1) there.

Most significantly, the common marked point cancels from (2).
Over the rational algebra the identity still holds when \(q>1\),
even though the grid points themselves need not be globally integral.
The normalized output in (4) does not consume denominator one or
the ordered word. The successful divisibility and nonvanishing therefore
do not complete the intended extraction.

## A nonlinear grid retains the word but not factorial integrality

The next choice keeps the marked lift in the differences:
\[
                   \alpha_i=\gamma+h\gamma^i,
                   \qquad 0\le i\le m.                     \tag{6}
\]
On \(q=1\) these are again globally integral and congruent modulo
the original \(J\). Set
\[
 Z_m(\gamma)=\prod_{0\le i<j\le m}(\gamma^j-\gamma^i).
\]
Then
\[
 \det[\alpha_i^j]=h^M Z_m(\gamma),\qquad
 N(\det[\alpha_i^j])=(-\Delta)^M N(Z_m(\gamma)).             \tag{7}
\]
The last factor is an integer, but it may be zero. No vanishing
component can be discarded to obtain a relation modulo the whole gcd.

Here division of each Newton column by \(j!\) is not automatically
integral. The attained control
\[
 w=(1,1,1,2,1,1,4),\quad (K,A)=(7,11),\quad
 \Delta=-139,\quad\rho=2363,\quad g=139,\quad q=1
\]
has complete balanced coordinates
\[
                       \gamma=(91,61,82,55,74,50,68).
\]
For the points (6), put
\(U=\prod_{r=0}^{2}(\alpha_3-\alpha_r)\). Direct reduction
in the complete integral basis gives
\[
                      U\bmod3=(0,0,1,1,2,0,0).             \tag{8}
\]
Thus \(U/3!\notin\mathcal O\). Its least coordinate
denominator is exactly 3. For instance its coordinate at position 2 is
\(23736545610213983096/3\). The quadratic Newton entry is integral
on this control, so the cubic test is essential.

At \(m=3\), even normalizing just the total determinant by
\(c_3=12\) fails: its norm has reduced denominator \(3^5\).
The exact undivided residual norm is
\[
 N(Z_3(\gamma))=
                    206100555594212144464087314735525758238720000.
\]
It can also be reconstructed from
\[
 N(\gamma)=395,\quad N(\gamma-1)=2704,\quad
 N(\gamma^2-1)=9474816,\quad N(\gamma^3-1)=4770118288,
\]
using \(Z_3=\gamma^4(\gamma-1)^3(\gamma^2-1)^2(\gamma^3-1)\).
The primes in the failed division need not be conductor primes.
This refutes the sign-neutral arithmetic transfer from integral
carrier points to ordinary divided Newton columns. It is not a
positive-survivor counterexample or a prohibition on selected
integer-valued operations with separately proved divisibility.

The degree and height costs remain even without factorial division.
As a polynomial in \(\gamma\), \(Z_m\) has degree
\[
              E_m=\sum_{j=1}^m j^2
                  =m(m+1)(2m+1)/6
\]
and coefficient sum at most \(2^M\). If all embeddings of
\(\gamma\) have absolute value at most \(H_\gamma\ge1\),
\[
 |N(\det[\alpha_i^j])|
       \le D^M\,2^{KM}H_\gamma^{KE_m}.                     \tag{9}
\]
The known qualified bound \(H_\gamma<g^{7/16}\) does not make
the extra factor in (9) small. It supplies no upper bound of the
form (1).

Nonvanishing can be proved on coprime cells, without extending that
claim to the whole algebra. If \(\gcd(K,A)=1\), then
\(X^K-2^A\) is irreducible over \(\mathbb Q\): every root has
2-adic valuation \(A/K\), so the constant coefficient of a monic
factor over \(\mathbb Q_2\) would have integral valuation only
when its degree is a multiple of \(K\). Thus the rational carrier
is a field in this case. On a positive cell with \(K<A<2K\),
its positive embedding has \(R=2^{A/K}\in(3,4)\) and
\[
                       |\gamma(R)|=\beta_*(R)/(R-3)>1.
\]
Every balanced basis monomial at \(R\) is at least 1.
Therefore \(\gamma\) is neither zero nor a root of unity,
and all factors of \(Z_m(\gamma)\) are nonzero in this field.
This discharges nonvanishing for (7) on that subset, but not its
height estimate. For noncoprime cells the zero-divisor issue remains.
Repeated trivial words give zero norms in (7) for \(m\ge2\);
they are kept as exceptions, not turned into binomials.

## A globally integral scalar repair still pays the conductor charge

One can repair factorial integrality by using an actual integer
coordinate instead of pretending that \(\mathcal O\) is a binomial
ring. On the positive integral domain choose a coordinate
\(n=-\gamma_r\ge1\), and set
\[
             b_i=\binom{n+i}{i},\qquad
             \alpha_i=\gamma+h b_i,\qquad 0\le i\le m.      \tag{10}
\]
The integers \(b_i\) strictly increase: their consecutive ratio
is \((n+i+1)/(i+1)>1\). Hence their Vandermonde is nonzero.
Let
\[
 R_m(n)=\frac{\prod_{i<j}(b_j-b_i)}{\prod_{j=1}^m j!}.
\]
This is a positive integer. Indeed it is the determinant of the
integer matrix \([\binom{b_i}{j}]_{i,j=0}^{m}\), since that
polynomial basis has leading coefficients \(1/j!\).
Consequently the normalized carrier determinant and its norm are
\[
              V_m/c_m=h^M R_m(n),\qquad
              D_m=(-\Delta)^M R_m(n)^K\ne0.                 \tag{11}
\]
Global integrality and the positive sign are used to
construct the integer sequence and ensure this nonvanishing.
All original conductor factors are present. But the exact height is
\[
                  \log|D_m|=M\log g+K\log R_m(n)             \tag{12}
\]
on the target, with the second term nonnegative. The available
elementary upper bound is
\[
                 1\le R_m(n)\le(n+m)^{E_m},
\]
because \(0<b_j-b_i<b_j\le(n+m)^j\) for \(i<j\).
For example \(R_2(3)=81\). At \(n=1\), \(b_i=i+1\)
and \(R_m(1)=1\). Thus this repair satisfies integrality,
original-gcd multiplicity and nonvanishing, but gives no saving in
the conductor term. Increasing the grid degree does not change (12).

## Projection, controls and post-mortem

The norm in (4), (7) or (11) cannot be replaced silently by a
linear trace. Although \(h\in J\), for \(K>1\)
\[
                            \operatorname{Tr}(h)=3K,
\]
which is 21, a unit modulo 139, at the attained integral control.
Ideal membership does not imply that every integer-valued linear
functional has conductor divisibility. Evaluation at the distinguished
quotient is different again; it sends the displayed determinants to
zero, without producing a nonzero integer value divisible by the
required power. No scalar functional of rank smaller than \(K\)
with the needed transfer is established here.

The mandatory controls retain original \((g,q)\) equal to
\((5,59),(1,26207),(139,1),(1,1),(781,1)\). The first has
the full determinant \(-295\), so (4) contains the additional
factor \(59^M\) rather than redefining its original gcd.
The near-trivial modulus is 1. The minus control tests the
sign-neutral algebraic division only. Trivial repetitions have
\(A=2K\), fail word primitivity, and may have zero components
in the nonlinear construction. No rank, run or spread bound has
been added to the positive target.

**Post-mortem.** The affine ideal grid succeeds at the divisibility
and nonvanishing tests, but cancels the complete marked point and
leaves exactly the conductor height. The power grid retains the word;
its proposed factorial repair fails already in degree 3 at an attained
integral control. Keeping it undivided retains the rank and cubic
degree costs in (9), with zero components still possible. The scalar
integer-valued repair uses global integrality and positivity correctly,
but its exact residual factor in (11) is a positive integer and its
available upper estimate still pays the whole conductor charge.

These are failures of the displayed constructions. They do not prove
that every ideal determinant or nonlinear global operation is useless.
A reopening needs a different word-dependent source of multiplicity
or a different integer scalar operation with proved transfer and size,
together with nonvanishing or a useful whole-conductor binomial when
zero. Merely projecting a norm, increasing the grid, or using ordinary
factorials in the carrier does not supply it. No controlled replacement
with the estimate (1) is constructed by these calculations; the hardest
quantitative link remains open. The
[evidence documentation](evidence/_index.md) specifies the exact finite
controls; the general formulas and failure analysis are proved above.
