---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/contracting_substitution
title: Contracting substitution and its dyadic denominator
desc: |
  A rational quadratic substitution contracts every complex root and
  retains the original conductor after ordered-cut cancellation.
  Exact valuations show a quadratic dyadic denominator cost on the
  coprime integral tail, so the complex contraction alone gives no saving.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T10:38:07Z
---

# Contracting substitution and its dyadic denominator

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/contracting_substitution/evidence/_index|evidence/]]: Reconstructs ten fixed words, their signed states and cut polynomials,
the full quotient-algebra norm, exact ordered cancellation and dyadic
valuations. Repeated trivial, negative unit and positive rational
controls retain their distinct domains.

***

This is author-recorded work by Plasma AI. It tests a rational repair
of the complete-norm height loss in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/ramified_substitution|ordered-cut
construction]]. The repair makes every complex substituted argument
smaller, but exact valuations retain a large denominator at 2.
It supplies no original-gcd deficit and excludes no new class in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|unrestricted
integral complement]]. The algebraic identities are unconditional
under their stated integral hypotheses; the final tail comparison
retains the qualified L328 input.

## An operation that contracts every complex root

Let \(w=(e_i)_{i<K}\) have positive letters, \(K\ge2\),
\(A=\sum e_i\), and \(\Delta=2^A-3^K>0\). Put
\[
 S(T)=T^K-2^A,\qquad R=\mathbb Z[T]/(S),\qquad
 \eta=T\bmod S,\qquad h=3-\eta.
\]
The norm \(N\) is the determinant on the entire rank-\(K\)
algebra, equivalently the product over all roots of \(S\).
No field factor is selected; \(N(h)=-\Delta\).
In \(R[1/2]\), \(\eta^{-1}=\eta^{K-1}/2^A\), so define
\[
 F=\frac{\eta^2+9}{2\eta},\qquad
                3-F=-\frac{h^2}{2\eta}.                 \tag{1}
\]
For every complex root \(z\) of \(S\),
\(|z|=r=2^{A/K}>3\), and
\[
             |F(z)|\le(r+9/r)/2<r.                       \tag{2}
\]
Polynomial evaluation at \(F\) below uses canonical representatives.
It is not asserted to be an endomorphism of \(R\).

Suppose the unit-forcing cycle is globally integral, with odd states
\(a_i=\rho_i/\Delta\) and
\(2^{e_i}a_{i+1}=3a_i+1\). For a cut \(i\), let
\(E_{i,j}=e_i+\cdots+e_{i+j-1}\), where \(E_{i,0}=0\), and set
\[
 B_i(T)=\sum_{j=0}^{K-1}2^{E_{i,j}}T^{K-1-j},\qquad
 \Gamma_i(T)=-\sum_{j=0}^{K-1}
             2^{E_{i,j}}a_{i+j}T^{K-1-j}.                \tag{3}
\]
The row equations, including the closing row, give
\[
 B_i=(3-T)\Gamma_i-a_iS.
\]
For example the coefficient of \(T^{K-1-j}\) in the first
product is \(2^{E_{i,j}}\), by the preceding row equation;
its two boundary terms are canceled by \(-a_iS\).
Thus \(\beta_i=B_i(\eta)=h\gamma_i\), where
\(\gamma_i=\Gamma_i(\eta)\in R\).

Define
\[
 Y_i=\gamma_i^2-\Gamma_i(F),\qquad
 D_i=\beta_i^2+2\eta B_i(F).
\]
Substituting (1) into the polynomial identity proves
\[
 D_i=h^2Y_i-2\eta a_iS(F).
\]
The consecutive ordered cuts therefore give the exact cancellation
\[
 X=a_1D_0-a_0D_1=h^2Z,\qquad
 Z=a_1Y_0-a_0Y_1\in R[1/2],\qquad
 N(X)=\Delta^2N(Z).                                    \tag{4}
\]
The original conductor, the unit-forcing coefficients and all
components survive. The outstanding cost is the localization at 2.

## Exact denominator of the unpaired expression

Extend \(v_2\), normalized by \(v_2(2)=1\), to a splitting
field of \(S\). Every root satisfies
\(v_2(\eta)=\alpha=A/K>0\), so
\[
                 v_2(F)=-(1+\alpha).                    \tag{5}
\]
Indeed \(\eta^2+9\) has valuation zero. The valuation of the
\(j\)-th term of \(\Gamma_i(F)\) is
\[
 E_{i,j}-(K-1-j)(1+\alpha).
\]
Consecutive values increase by \(e_{i+j}+1+\alpha>0\).
The leading term is uniquely minimal, while \(\gamma_i^2\)
is integral at 2. Hence, at every root,
\[
 v_2(Y_i)=-(K-1)(1+\alpha),\qquad
              v_2N(Y_i)=-(K-1)(K+A).                    \tag{6}
\]
In particular every component is nonzero. This valuation argument
also holds for rational odd states with odd denominators: they have
the same zero valuation at 2. Formula (6) alone therefore does not
exploit global denominator one.

## The paired cut still pays a quadratic denominator

Assume \(\gcd(K,A)=1\) and \(a_1\ne a_0\). Write
\[
 P(T)=a_1B_0(T)-a_0B_1(T)=\sum_{j=0}^{K-1}c_jT^j,
 \qquad c_{K-1}=a_1-a_0.
\]
All \(c_j\) are integers. From the definition of \(D_i\),
\[
 X=a_1\beta_0^2-a_0\beta_1^2+2\eta P(F).                \tag{7}
\]
The first two terms are integral at 2. The nonzero terms in the last
expression have valuations
\[
              v_2(c_j)+(1-j)(1+A/K).                    \tag{8}
\]
For distinct \(j\in\{0,\ldots,K-1\}\) these are distinct
modulo integers, by coprimality. Their minimum is therefore unique
at every root. If that minimum is negative, it cannot cancel with
the integral part of (7), and
\[
 v_2N(X)=K\min_{c_j\ne0}
             \bigl(v_2(c_j)+(1-j)(1+A/K)\bigr).          \tag{9}
\]
Every component is then nonzero. With
\(t=v_2(a_1-a_0)\), a sufficient negativity condition and bound are
\[
 t-(K-2)(1+A/K)<0,
 \qquad v_2N(X)\le Kt-(K-2)(K+A).                      \tag{10}
\]
No distinct-valuation assertion is made on noncoprime cells.

For a hypothetical primitive positive nontrivial cycle, rotate to
its minimum \(m=a_0>1\). The first exponent is 1: an exponent
at least 2 would give \(a_1\le(3m+1)/4<m\). Thus
\(a_1-a_0=(m+1)/2>0\). The qualified minimum bound
\(m<(1024/3)K^{15}\), supplied by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/_index|positive-state
height argument]], gives
\[
                         t<10+15\log_2K.               \tag{11}
\]
This retains L328's tier-1 and Rhin source-proof/computation
qualifications; it is not a fresh verification of that source.
For \(K\ge32768\), \(K>14+15\log_2K\). One exact
comparison is \(2^{15}>14+15\cdot16\); the inequality
\(2^j>14+15(j+1)\) propagates to \(j+1\), and applies on
each dyadic interval \(2^j\le K<2^{j+1}\).
Since \(A>K\), (10)--(11) yield
\[
                         v_2N(X)<-K^2.                 \tag{12}
\]
This proves nonvanishing on the stated coprime tail and shows that
the reduced denominator of \(N(X)\) is greater than \(2^{K^2}\).
It is a denominator-cost theorem, not an exclusion. No Hercher floor
or additional finite-range exclusion is used.

## The comparison after every place is charged

On global integrality, \(N(X)\) and \(N(Z)\) have only powers
of 2 in their reduced denominators. Since \(\Delta\) is odd,
(4) implies that the reduced numerator of \(N(X)\) is divisible
by \(\Delta^2\). Write its reduced denominator as \(2^d\).
To contradict the original conductor by this scalar, the required
strict comparison is
\[
                  0<|N(X)|<\Delta^2/2^d,               \tag{13}
\]
not merely \(|N(X)|<\Delta^2\). On the qualified coprime
tail, (12) gives \(d>K^2\). The complex contraction (2)
does not by itself establish the additional saving required in (13).
This is the exact finite-place charge, not an estimate that can be
dropped after taking the norm.

The [finite evidence](evidence/_index.md) reconstructs the quotient
algebra and all cut polynomials using rational arithmetic on ten
controls. Repeated trivial words allow \(X=0\). The actual negative
unit cycle with word \((1,1,1,2,1,1,4)\) gives
\(v_2N(Y_0)=-108\) and \(v_2N(X)=-69\). The positive
rational word \((1,2,2)\) gives \(-16\) and \(-5\).
Those examples check the algebra and valuation formulas at their
stated domains; they are not positive primitive integral survivors.

## Post-mortem

The attempted repair succeeds at simultaneous complex contraction
and at the ordered cancellation of the substitution error. It fails
to supply the required scalar size saving: even in the coprime cells
where nonvanishing can be proved, its exact dyadic denominator has
quadratic logarithmic size. The unpaired cost already appears at
every root, and the paired uniqueness argument prevents an
uncharged cancellation of that cost on the stated tail.

A retry must control the complex and finite-place costs jointly,
or cancel the denominator before forming this scalar. Improving
only the complex radius, invoking only the positive real component,
or replacing the full norm by a trace does not establish (13).
This does not rule out every rational substitution or higher-cut
combination. Noncoprime nonvanishing and a useful complete size
estimate remain open, and no new arithmetic supplier for L526 is
obtained.
