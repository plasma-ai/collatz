---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/ramified_substitution
title: "Ramified substitution and cancellation across ordered cuts"
desc: |
  Quadratic and cubic substitutions preserve the original quotient but
  their defining-relation error retains a first conductor layer.
  A determinant using two ordered integral cuts cancels that error.
  Positivity supplies one nonzero component. The full norm retains the
  conductor factor and its simultaneous height bound remains insufficient.
tags: []
sources: []
created: 2026-10-21T08:27:13Z
updated: 2026-10-21T08:27:13Z
---

# Ramified substitution and cancellation across ordered cuts

***

**Standing and target.** This author-recorded argument by Plasma AI tests
a nonlinear operation on the globally integral marked lift in the
[whole-conductor sketch](_index.md). Its identities, scoped failures and
nonvanishing statement are proved below. It supplies no improved
exponent determinant, conductor upper bound or new integral exclusion.
The quantitative extraction link remains open.

The attempted supplier is a nonzero scalar with original-gcd
multiplicity and the degree-dependent height in that sketch, or a useful
binomial consequence of its vanishing. In particular, with
\(M=n(n+1)/2\), the sufficient target remains
\[
 g^M\mid D_n\ne0,\qquad
 \log|D_n|\le C(An+n^3)\log(2A(1+2^A/\Delta)),
 \quad 2\le n\le\lceil\sqrt A\rceil.                 \tag{T}
\]
Here \(C\) must be effective and absolute. No such family is
constructed. The tests distinguish formal multiplicity, an exact
integral correction, and a correction retaining two ordered cuts.

## Complete algebra and the marked integral polynomial

Use the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|complete
rank-\(K\) carrier]], with \(\eta^K=2^A\), \(h=3-\eta\),
\(N(h)=-\Delta\), and
\[
 \mathcal O/(h,\beta)=\mathbb Z/g\mathbb Z,
 \qquad g=\gcd(\Delta,\rho),\qquad q_w=|\Delta|/g.
\]
Every component is retained. Work first in its suborder
\(R=\mathbb Z[\eta]\simeq\mathbb Z[T]/S(T)\), where
\[
 S(T)=T^K-2^A,\qquad
 B(T)=\sum_{j<K}2^{E_j}T^{K-1-j},\qquad \beta=B(\eta).
\]
This suborder has the same rational algebra and multiplication norms
as \(\mathcal O\). Its index is a power of 2, as proved in the
[unit-gap calculation](unit_gap_cofactor.md); no component is removed.
Also \(R/(h)=\mathbb Z/|\Delta|\mathbb Z\).

Put \(a=\rho/\Delta\), with this signed convention even on a
minus control. The exact polynomial is
\[
 \Gamma(T)=-\frac{aS(T)+B(T)}{T-3},\qquad
 B(T)=(3-T)\Gamma(T)-aS(T).                         \tag{1}
\]
It has degree less than \(K\). On \(q_w=1\), \(a\) is an
integer, synthetic division gives \(\Gamma\in\mathbb Z[T]\),
and \(\gamma=\Gamma(\eta)=h^{-1}\beta\) is globally integral
already in \(R\). On rational controls (1) remains valid over
\(\mathbb Q\); its integrality is not asserted.

## The first conductor layer survives ramified substitution

For \(p\in\{2,3\}\), define
\[
 F_p(T)=3-(3-T)^p,
 \qquad F_2=-T^2+6T-6,
 \qquad F_3=T^3-9T^2+27T-24.
\]
For the unique representative \(P\) of degree less than \(K\), set
\[
 \Psi_p(P(\eta))=P(F_p(\eta)),\qquad
 \delta_p(P(\eta))=\frac{P(\eta)^p-P(F_p(\eta))}{p}.          \tag{2}
\]
These are operations using canonical representatives, not asserted
ring endomorphisms. Since \(F_p(T)=T^p\bmod p\), reduction modulo
\(p\) makes the two terms in (2) equal. Thus \(\delta_p\) maps
\(R\) to \(R\). The two coefficient sums of \(F_p\) are 13
and 61. The operation degree is \(p\), substitution degree is at
most \(p(K-1)\), and the module rank remains \(K\).

There is exact transfer at the original quotient. For \(\beta\),
evaluation of (2) in \(\mathcal O/(h,\beta)\) is
\[
              (\rho^p-\rho)/p=0\pmod g.                     \tag{3}
\]
Both 2 and 3 are units modulo \(g\). Formula (3) holds on rational
words as well; it does not replace their original \(g\) by
\(|\Delta|\).

The tempting inference on \(q_w=1\) is
\(\delta_p(\beta)\in(h^p)\), since
\(3-F_p(\eta)=h^p\). Its exact error is
\[
 C_p=\frac{S(F_p(\eta))}{p}\in R,
 \qquad
 \delta_p(\beta)=h^p\delta_p(\gamma)+aC_p.                  \tag{4}
\]
Indeed, modulo \(p\), \(S(F_p(T))=S(T)^p\), proving the
integrality of \(C_p\); substituting (1) proves (4). This uses
the actual integral cofactor, not a relaxed local lift.

Write \(D=|\Delta|\). The error has an integral quotient
\(C_p/h\in R\). To see this, \(pC_p\) vanishes in \(R/hR\),
and \(p\) is a unit there. Its residue follows by expansion in
\(h\):
\[
 pC_p=(3-h^p)^K-(3-h)^K,
 \qquad
 \frac{C_p}{h}=p^{-1}K3^{K-1}\pmod h.                        \tag{5}
\]
Multiplication by \(h\) is injective, since its determinant is
nonzero. Hence on \(q_w=1\), (4)--(5) prove the exact criterion
in the complete algebra
\[
       \delta_p(\beta)\in(h^2)
       \quad\Longleftrightarrow\quad g\mid aK.               \tag{6}
\]
There is no omitted ramified prime: \(3\) and \(p\) are units
modulo the whole \(g=D\). When \(g=1\), the criterion is vacuous.

For a hypothetical positive integral survivor, rotate to its minimum
\(a=m\). The qualified L328 width comparison in the
[minimum calculation](unit_forcing_tests.md) gives
\[
 m<\frac{1024}{3}K^{15},\qquad
 g>\frac{2^K}{1024K^{14}}.
\]
For \(K\ge32768\), these imply \(0<mK<g\). One elementary
comparison is \(2^K>(1024^2/3)K^{30}\): if
\(2^j\le K<2^{j+1}\), \(j\ge15\), then
\(2^j>20+30(j+1)\), from the base case and doubling induction.
Thus neither operation in (2) reaches even the second conductor
layer on this qualified tail. This is a failure of the proposed
multiplicity inference on the target, not a cycle exclusion.
Rhin's source-proof and computation qualification is unchanged.
The fixed-defect theorem is not used.

An actual ring endomorphism cannot provide the same repair for free.
If a unital \(\mathbb Z\)-algebra endomorphism \(\psi\) of
\(\mathcal O\) had \(\psi(h)\in h^2\mathcal O\), then
\[
 \Delta=(3-\psi(h))^K-3^K\in h^2\mathcal O.
\]
But \(\Delta/h=-K3^{K-1}\bmod h\), so this requires
\(D\mid K\). In particular it is impossible on the same tail,
where \(D>K\). This is a necessary condition only; no existence
claim is made when it holds. The argument uses no field or
integral-closure assumption.

**Post-mortem.** The globally integral lift did not cure the defect:
substitution fails to respect \(S\), and the failure has the
first-order residue (5). Subtracting \(aC_p\) repairs the identity
exactly, but gives
\[
 N(\delta_p(\beta)-aC_p)=(-\Delta)^pN(\delta_p(\gamma)).     \tag{7}
\]
The residual norm is an integer on \(q_w=1\). When nonzero it has
absolute value at least one; when zero, some component vanishes,
which is not a proved binomial consequence. A replacement must use
the marked word beyond this single corrected expression. Increasing
the substitution degree does not itself supply that missing estimate.

## Cancellation using two consecutive marked cuts

There is a concrete word-dependent replacement for subtracting the
error. Let subscripts 0 and 1 denote a word and its first rotation,
put \(a_i=\rho_i/\Delta\), and retain their polynomials
\(B_i,\Gamma_i\). Directly from their prefixes,
\[
 2^{e_0}B_1(T)=TB_0(T)-S(T),\qquad
 2^{e_0}a_1=3a_0+1,
\]
\[
             2^{e_0}\Gamma_1(T)=T\Gamma_0(T)+a_0S(T).       \tag{8}
\]
The two copies of (4) have the same \(C_p\). Their determinant
cancels it:
\[
 X_p=a_1\delta_p(\beta_0)-a_0\delta_p(\beta_1)=h^p Z_p,
\]
\[
 Z_p=a_1\delta_p(\gamma_0)-a_0\delta_p(\gamma_1)\in R
       \quad(q_w=1).                                      \tag{9}
\]
This keeps the ordered unit equation (8) and uses global integrality
before taking a norm. It has the exact full-norm identity
\[
                         N(X_p)=(-\Delta)^pN(Z_p).           \tag{10}
\]
For rational controls (9) holds over \(\mathbb Q\), but its
scalar norms need not be integers. Their original gcd is unchanged.

Of these two operations, the quadratic version has lower degree,
and positivity gives a nonvanishing statement. On a nontrivial positive integral word,
rotate to \(a_0=m\). The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integer-entrance
argument supplies positive odd integer states]]. None is 1; that
would force the trivial minimal cycle. Hence \(m\ge3\), \(K\ge2\)
and \(e_0=1\): an exponent at least 2 would send \(m\) below
itself. Thus \(a_1=(3m+1)/2\).

Let \(r=2^{A/K}\), so \(3<r\le3+1/m\) by multiplying
the unit equations. Set
\[
 y=r-3,\quad f=F_2(r)=3-y^2,\quad
 G=-\Gamma_0(r),\quad H=-\Gamma_0(f).
\]
All coefficients of \(-\Gamma_0\) are positive, so
\(0<H<G\), \(G\ge mr^{K-1}>1\), and \(0<f<r\).
Using (8) in (9) at this embedding gives
\[
 2Z_2(r)=
 \left(a_1-\frac{mr^2}{4}\right)G^2
 +\left(a_1-\frac{mf}{2}\right)H
 -\frac{m^2}{2}(r^K-f^K).                                  \tag{11}
\]
The first coefficient is less than \((2-3m)/4\le-7/4\).
The second is \((1+my^2)/2\le2/3\). Therefore
\[
                 2Z_2(r)<-\frac74G^2+\frac23G<0.            \tag{12}
\]
This proves \(Z_2\ne0\) in the complete rational algebra.
If \(\gcd(K,A)=1\), it also proves \(N(Z_2)\ne0\).
Indeed all roots of \(T^K-2^A\) have 2-adic valuation \(A/K\).
The constant term of a monic factor over \(\mathbb Q_2\) of
degree \(j\) would have integer valuation \(jA/K\), forcing
\(K\mid j\). Thus the polynomial is irreducible and the algebra
is a field in precisely this use. For other cells (12) does not
rule out a zero component elsewhere; no component is discarded.

## Height, degree and the deciding limitation

The nonzero real component in (12) is not a whole-conductor height
bound. The available simultaneous estimate is explicit. Put
\(R_0=3+1/m\le10/3\). The coefficients of \(-\Gamma_i\)
start at \(a_i\) and have successive ratios at most \(R_0\).
For every root \(\xi\) of \(S\),
\[
 |\Gamma_i(\xi)|\le K a_i R_0^{K-1},\qquad
 |F_2(\xi)|\le3+(3+r)^2<52,
\]
\[
                   |\Gamma_i(F_2(\xi))|\le K a_i52^{K-1}.
\]
Since \(a_1<2m\), (2) and (9) give
\[
 |Z_2(\xi)|\le
 3m^3K^2R_0^{2K-2}+2m^2K52^{K-1}
 \le(3m^3K^2+2m^2K)52^{K-1}.                               \tag{13}
\]
Consequently, when the full norm is nonzero,
\[
 \log|N(X_2)|\le
 2\log g+K\log(3m^3K^2+2m^2K)+K(K-1)\log52.               \tag{14}
\]
The first term is the exact exposed conductor charge, not a saving.
The last term has order \(K^2\), even with the qualified polynomial
bound on \(m\). The operation has degree 2; including its scalar
cut weights gives total marked-coordinate degree at most 3, and the
full norm degree at most \(3K\). The cubic variant has degree at
most \(4K\) after its norm. No bound on runs or circuit count is used.

For comparison, direct power-basis coefficient control gives
\[
 \|\Psi_p(P)\|_1
 \le 2^{(p-1)A}L_p^{K-1}\|P\|_1,
 \qquad L_2=13,\quad L_3=61,                                \tag{15}
\]
because reduction of degree at most \(p(K-1)\) uses at most
\(p-1\) factors \(2^A\). Changing to the balanced witness
does not silently remove this issue: its polynomial representative
can have powers-of-two denominators, while (2) was proved integral
on \(R\). Any extension needs its division and clearing costs.

**Post-mortem.** Two ordered cuts really do remove the reduction error,
and positivity proves (12). The attempted nonlinear supplier stops
at simultaneous height and, in noncoprime cells, full nonvanishing.
The other embeddings evaluate \(\Gamma\) at \(F_2(\xi)\),
whose modulus need not be near the small real value \(f\).
Taking the full norm retains those costs and (10) retains the complete
conductor power. A trace or one component is not a justified replacement
for that norm. The existing
[trace projection control](ideal_interpolation_grids.md) already shows
that even \(\operatorname{Tr}(h)\) can be a unit modulo original \(g\).
No estimate here turns (13) into (T), and no special-zero implication
produces the required binomial. These are limitations of this operation
and its proved estimates, not impossibility results for all nonlinear
methods. A retry needs a simultaneous cancellation estimate or a
different scalar transfer with proved multiplicity; raising the degree
or retaining only (12) does not repair the present calculation.

## Exact controls and remaining implication

The checks retain these signed original data:

| Word | \(\Delta\) | \(\rho\) | \(g\) | \(q_w\) |
| --- | ---: | ---: | ---: | ---: |
| \((1,1,1,2,1,4)\) | 295 | 745 | 5 | 59 |
| \((1,2,2,2,2,2,2,2)\) | 26207 | 30581 | 1 | 26207 |
| \((1,1,1,2,1,1,4)\) | -139 | 2363 | 139 | 1 |
| \((2)\) | 1 | 1 | 1 | 1 |
| \((2)^5\) | 781 | 781 | 781 | 1 |

The first full determinant is \(-295\). The minus control uses
\(a_0=-17,a_1=-25\) in (1), although its positive minus-forcing
orbit starts at 17. In (6) the quadratic and cubic residues
\(\delta_p(\beta)/h\bmod g\) are respectively 62 and 134.
For \((2)^5\) they are 593 and 135. Thus all four tests fail
second-layer divisibility, exactly as (6) predicts.

The paired quadratic minus control is nonzero, with
\[
 N(Z_2)=228003037867579304566917645682484286244625271415111680,
 \qquad N(X_2)=139^2N(Z_2).
\]
Its scalar norm has bit length 192. Both paired operations vanish
identically on every repetition of the trivial word, since the two
cuts agree. Repetitions with \(K>1\) are nonprimitive; all have \(A=2K\).
For the noncoprime rational control, \(N(X_p)\) has reduced
denominator \(59^6\), for both \(p=2,3\). For the near-trivial
control it has denominator \(26207^8\), and the original modulus
is 1. Neither rational norm is an integer certificate on the target.

The [evidence record](evidence/_index.md) describes exact polynomial,
full multiplication-determinant and residue checks. Universal statements
above rest on their proofs, not finite extrapolation. The original
domain remains the specified integral complement, with all existing
source qualifications and finite-remainder obligations.

The remaining implication is unchanged: global denominator one,
positive unit forcing and the complete word must yield a contradiction.
At global denominator one \(g=\Delta\), so by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin|full-conductor
comparison]] a relation modulo \(g\) with \(0<|Av+Ku|\le3AK/4\) does
not exist at cells with \(A\ge88+112\log_2K\), and the stronger
effective subquadratic bound fails beyond a threshold set by its
constants; either output, or an equally sufficient conductor upper
bound, is the exclusion itself there. Neither (6) nor (9)--(14)
supplies it. No controlled successor operation is selected by these
calculations, and no exhaustion theorem about the wider link is claimed.
