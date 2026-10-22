---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/unit_gap_cofactor
title: "The exact unit-gap cofactor and its missing height bound"
desc: |
  The primitive integer cofactor at 3 retains the original denominator
  in every coefficient gap. A proposed exponential minimum bound would
  control the whole conductor, but annulus and dyadic discriminant
  estimates do not establish it. The exact unit-gap implication is open.
tags: []
sources: []
created: 2026-10-20T23:03:24Z
updated: 2026-10-20T23:03:24Z
---

# The exact unit-gap cofactor and its missing height bound

***

This is an author-recorded argument by Plasma AI for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|whole-conductor
ideal attempt]]. The cofactor identities and the limitations of the
displayed discriminant comparison are proved here. The proposed minimum
bound is not proved. No positive integral cycle is excluded by this page.

## Exact polynomial, denominator and integral lift

For a positive exponent word, put
\[
 K=|w|,\quad A=\sum_i e_i,\quad E_j=\sum_{i<j}e_i,\quad
 S(T)=T^K-2^A,\quad B(T)=\sum_{j<K}2^{E_j}T^{K-1-j},
\]
\[
 \Delta=2^A-3^K,\quad \rho=B(3),\quad
 g=\gcd(\Delta,\rho),\quad q_w=|\Delta|/g.
\]
For either forcing sign \(c\in\{1,-1\}\), let
\(x_0=c\rho/\Delta=a_0/q_w\) in lowest terms and propagate
\(2^{e_j}x_{j+1}=3x_j+c\). The rational orbit closes. All its
reduced denominators equal \(q_w\): rotating the numerator gives
\(2^{e_j}\rho_{j+1}=3\rho_j+\Delta\), and \(\Delta\) is
coprime to 6. Its reduced numerators \(a_j=q_wx_j\) are odd.

The integer polynomial
\[
 F(T)=a_0 S(T)+c q_w B(T)
\]
has root 3. Its cofactor is exactly
\[
 Q(T)=\frac{F(T)}{T-3}
     =\sum_{j=0}^{K-1}b_jT^{K-1-j},\qquad
 b_j=q_w2^{E_j}x_j=2^{E_j}a_j.                 \tag{1}
\]
Indeed, synthetic division starts with \(b_0=a_0\), and the
branch equations give every next coefficient and the last remainder:
\[
 b_{j+1}-3b_j=cq_w2^{E_j}\quad(0\le j<K-1),\qquad
 2^Aa_0-3b_{K-1}=cq_w2^{E_{K-1}}.              \tag{2}
\]
Thus \(v_2(b_j)=E_j\). For \(K\ge2\),
\(\gcd(b_0,b_1)=\gcd(a_0,3a_0+cq_w)=1\), so \(Q\) is
primitive. For \(K=1\), \(\rho=1\) and \(|a_0|=1\), so
the same assertion holds. Polynomial primitivity therefore holds for
the rational controls too; it does not mean \(q_w=1\).

In the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|complete
rank-\(K\) carrier]], \(\eta^K=2^A\), \(h=3-\eta\), and
\(\beta=B(\eta)\). Since multiplication by \(h\) has nonzero
determinant \(-\Delta\), it is invertible over
\(\mathcal O\otimes\mathbb Q\). Substitution into (1) gives
\[
             Q(\eta)=-cq_w h^{-1}\beta.         \tag{3}
\]
The quotient remains \(\mathcal O/(h,\beta)=\mathbb Z/g\mathbb Z\),
with the original \(g\). On the positive integral domain, \(c=1\)
and \(q_w=1\), so (3) is the actual integral lift. For a rational
word, dividing \(Q(\eta)\) by \(q_w\) need not preserve
integrality. No component, denominator or forcing multiplier is removed.

The powers of \(\eta\) have a nontrivial integral index. With
\(d=\gcd(K,A)\), \(k=K/d\), \(a_*=A/d\), and
\(sk+ra_*=1\), the carrier proof gives
\[
 \eta^j=2^{\lfloor a_*j/k\rfloor}
 t^{a_*j-k\lfloor a_*j/k\rfloor}
 z^{-sj-r\lfloor a_*j/k\rfloor}.
\]
The \(K\) basis positions are distinct. Hence
\[
 [\mathcal O:\mathbb Z[\eta]]
 =2^{\sum_{j=0}^{K-1}\lfloor Aj/K\rfloor}
 =2^{(AK-A-K+d)/2}.                              \tag{4}
\]
For the last equality, the fractional parts of \(Aj/K\) are
\(0,1/k,\ldots,(k-1)/k\), each repeated \(d\) times.
A lattice argument changing between these orders must account for (4).
These powers of 2 are units modulo \(g\); the index is not an
automatic loss of conductor divisibility.
None of these statements assumes that \(\mathcal O\) is a field or
integrally closed.

## The proposed inequality and its exact consumer

Take the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|original
integral complement]]: primitive positive words other than \((2)\),
with \(\Delta>0\), \(\Delta\mid\rho\), and \(K<A<2K\),
less only the qualified exclusions stated there. Rotate to
\(x_0=m=\min_jx_j\). The proposed estimate is
\[
             (mK^2)^{64}\ge2^K.                  \tag{H}
\]
The constant 64 is an unproved trial constant. There is no auxiliary
polynomial or arithmetic theorem here proving (H).

The implication from (H) to a whole-conductor bound is elementary.
The exact positive branch equations give
\[
 \varepsilon=A\log2-K\log3
   =\sum_j\log(1+1/(3x_j))<\frac K{3m},
\]
\[
 g=\Delta=2^A(1-e^{-\varepsilon})<\frac{2^AK}{3m}.
\]
Consequently (H) would imply
\[
           \log_2 g<A-K/64+3\log_2K-\log_2 3.    \tag{5}
\]
The qualified conductor lower bound from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
measure]], as derived in the combined sketch, is
\[
           \log_2\Delta>A-10-14\log_2K.
\]
The two bounds would force
\(K/64<10+17\log_2K-\log_2 3\). This is impossible for
\(K\ge32768\). Indeed, if \(2^j\le K<2^{j+1}\), \(j\ge15\),
then \(K/64\ge2^{j-6}>10+17(j+1)\); the last comparison holds
at 15 and persists by induction.

The remainder \(K<32768\) is covered only if the already qualified
Hercher all-period floor in the combined sketch is consumed: more than
\(7.20\cdot10^{10}\) odd members, JIS Corollary 24, Table 1,
final all-\(m\) row. Its source proof and computation remain
unverified here. L328 retains Rhin's source-proof qualification.
Without the floor, this finite remainder is an additional obligation.
The fixed-defect integral theorem is not a premise of this comparison;
L576 and L587 are not exclusions.

## What the cofactor size and Newton data give

For a positive rational orbit with \(c=1\), rotate to its minimum \(a_0/q_w\)
and write \(n=K-1\). All coefficients are positive and
\[
       3<\frac{b_{j+1}}{b_j}
        =3+\frac{q_w}{a_j}\le R:=3+q_w/a_0.
\]
Every zero \(\alpha\) of \(Q\) therefore satisfies
\[
              3<|\alpha|\le R,\qquad
              H(Q)=b_n\le a_0R^n.               \tag{6}
\]
Here is a direct annulus proof. If \(R_0\) is the largest adjacent
coefficient ratio, then \((T-R_0)Q(T)\) has positive leading
coefficient and all other coefficients nonpositive. At a positive
real \(r>R_0\), its leading term exceeds the sum of the absolute
values of its other terms, since \((r-R_0)Q(r)>0\). The triangle
inequality excludes a zero of modulus \(r\). Applying the same
argument to the reciprocal polynomial proves the lower bound by the
smallest ratio, which is strictly greater than 3. For \(K=1\)
there are no zeros.

The attempted nonlinear operation was to compare the discriminant's
dyadic divisibility with its archimedean size. Suppose \(n\ge2\)
and \(\operatorname{Disc}(Q)\ne0\). Let
\(\lambda_1,\ldots,\lambda_n\) be the 2-adic valuations of its
roots, with multiplicity, normalized by \(v_2(2)=1\). The leading
coefficient is odd, so their sum is exactly \(E_n\). The root
valuations are the slopes of the lower polygon of \((j,E_j)\).
The ultrametric inequality gives the usual Newton-data lower bound
\[
 v_2(\operatorname{Disc}(Q))\ge
 L:=2\sum_{i<j}\min(\lambda_i,\lambda_j).
\]
On the other hand the Vandermonde determinant, with each root divided
by \(R\), has rows of Euclidean norm at most \(\sqrt n\).
Thus
\[
 |\operatorname{Disc}(Q)|
       \le a_0^{2n-2} n^n R^{n(n-1)}.             \tag{7}
\]

These bounds cannot establish (H). In fact
\[
 L\le(n-1)\sum_i\lambda_i=(n-1)E_n
      \le n(n-1)\log_2 R.                        \tag{8}
\]
The first inequality is \(2\min(u,v)\le u+v\). For the second,
the constant-term product and the minimum cut give
\[
       2^{E_n}\le2^{E_n}a_n/a_0
         =\prod_i|\alpha_i|\le R^n.
\]
Hence the upper bound in (7) divided by \(2^L\) is at least
\(a_0^{2n-2}n^n\), even when \(q_w=1\) and \(a_0=m\).
The comparison is compatible with every integer \(m\ge1\);
it supplies no lower bound beyond that. This conclusion concerns
the displayed Newton-data lower bound, not the possibly larger actual
valuation of the discriminant. Extra root coincidences or arithmetic
cancellation would require a new estimate. If the discriminant is zero,
a separate useful alternative is also owed. Its vanishing is not a
proved word-periodicity criterion.

Even the general root-location and irreducibility relaxation fails.
The polynomial
\[
                     Q_0(T)=T^{4096}+2^{6555}
\]
is monic and primitive, has all complex roots in \(3<|T|<4\),
and all 2-adic root valuations \(6555/4096\). Since these integers
are coprime, any monic factor over \(\mathbb Q_2\) has degree
divisible by 4096: its constant-term valuation is its degree times
\(6555/4096\), and must be an integer. Thus it is irreducible,
yet with \(K=4097\) and leading coefficient 1 it violates (H).
It lacks (2) and is not a cycle counterexample.

**Post-mortem.** The discriminant operation reads the dyadic coefficient
valuations and all complex roots, but its available lower bound never
exceeds the radius contribution in its upper bound. Neither a larger
degree nor using the full Newton polygon fixes that comparison. The
cofactor target remains open. A repair would need a lower bound for
additional arithmetic divisibility, with a nonvanishing alternative and
a proved height saving, or an operation using more of the exact gaps.
The [cyclic elimination attempt](cyclic_cofactor_elimination.md) keeps
the endpoint and tests that replacement directly.

## Required controls and limits of the reformulation

The primitive word \((1,1,1,2,1,4)\) has
\((\Delta,\rho,g,q_w)=(295,745,5,59)\). Its cofactor coefficients
are \((149,506,1636,5144,15904,49600)\). Every gap in (2) retains
59; the full multiplication determinant \(-295\) is not its modulus.
The near-trivial word \((1,2,2,2,2,2,2,2)\) retains
\((g,q_w)=(1,26207)\).

For \((1,1,1,2,1,1,4)\), \(\rho=2363\), \(\Delta=-139\)
and \(q_w=1\). With plus forcing its origin is \(-17\) and
the cofactor coefficients are negative. With minus forcing the
origin is 17 and the gaps have multiplier \(-1\). Neither case
satisfies the positive plus-forcing assumptions of (H).

The actual trivial word has \(Q=1\). For \(K\) repetitions,
\[
                  Q(T)=\frac{T^K-4^K}{T-4}.
\]
The leading coefficient is 1 and all gaps have multiplier one.
At \(K=4096\), (H) fails. These words are nonprimitive and have
\(A=2K\), both outside the target. Polynomial primitivity does
not replace word primitivity.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/large_gcd_families|primitive
large-gcd family]] also refutes dropping \(q_w=1\). With
\(K=6n(n+1)\), its least-row numerator is less than
\(3\,2^{10(2n+1)}/295\). At \(n=512\) this gives
\((a_0K^2)^{64}<2^K\). This is a consequence of the retained
family bounds, not a computation of a million-letter word. Its
denominator is not one. For a scalar lift with positive integer \(t\),
integer rows \(X_j=t a_j\) and forcing \(tq_w\), its cofactor is \(tQ\).
Its content is \(t\), so primitive normalization returns \(Q\)
and its original multiplier \(q_w\). It does not create unit forcing.

The exact remaining implication is (H) from positivity, the primitive
word and **all** of (1)--(2) with \(q_w=1\), or another effective
estimate sufficient in (5). Those coefficient equations recover the
integer cycle itself. Merely displaying them, their degree \(K-1\),
or the index (4) does not make this implication easier. No bound on
run count, rank, coefficient spread or maximum height is assumed.
The [evidence description](evidence/_index.md) specifies the finite
identity checks and the scopes of the controls.
