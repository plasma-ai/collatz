---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/linear_phase_boundary
title: "What a linear unit-carry phase can separate"
desc: |
  The coefficient annihilator modulo the original gcd contains the
  original edge-row lattice with cyclic quotient of order Delta/g.
  Integer edge combinations cannot separate a real box containing
  the rational fixed orbit. A constructed separator on a large-gcd
  control uses precisely its nontrivial denominator.
tags: []
sources: []
created: 2026-10-20T22:15:00Z
updated: 2026-10-20T22:20:00Z
---

# What a linear unit-carry phase can separate

**Standing.** Author-recorded arguments and construction by Plasma AI.
This tests the coefficient construction proposed in the
[small-box sketch](_index.md). It neither excludes a new integral
cycle class nor refutes all possible arithmetic uses of the box.

## The full coefficient lattice

Fix a positive word of length \(K\ge2\), \(\Delta=2^A-3^K>0\),
\(g=\gcd(\Delta,\rho)\), and \(q=\Delta/g\). Write its edge
matrix in edge order as
\[
             (Mx)_i=-3x_i+2^{e_i}x_{i+1}.                    \tag{1}
\]
This is a cyclic row shift of the matrix used in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/_index|integer-firing
argument]]. In this convention \(\det M=(-1)^{K-1}\Delta\),
and its unique rational fixed orbit is \(x^*=M^{-1}{\bf1}\).

Let \(a_i=3^i2^{-E_i}\pmod g\), as in the box, and define
\[
 \mathcal L_g=\{\ell\in\mathbb Z^K:\ \ell\cdot a=0\pmod g\},
 \qquad \mathcal R=M^{\mathsf T}\mathbb Z^K.                  \tag{2}
\]
The map \(\ell\mapsto\ell\cdot a\) is onto
\(\mathbb Z/g\mathbb Z\), because \(a_0=1\); hence
\([\mathbb Z^K:\mathcal L_g]=g\). Every edge row annihilates
\(a\), so \(\mathcal R\subseteq\mathcal L_g\), whereas
\([\mathbb Z^K:\mathcal R]=\Delta\).

For the cyclicity assertion, form the same slope vector modulo the
full \(\Delta\). It is annihilated by \(M\) modulo \(\Delta\)
without any condition on \(\rho\). Its coefficient map is onto
\(\mathbb Z/\Delta\mathbb Z\), and its kernel has the same
index as \(\mathcal R\). Therefore
\[
 \mathbb Z^K/\mathcal R\simeq\mathbb Z/\Delta\mathbb Z,
 \qquad \mathcal L_g/\mathcal R\simeq\mathbb Z/q\mathbb Z.  \tag{3}
\]
In particular \(q\ell\in\mathcal R\) for every
\(\ell\in\mathcal L_g\). This retains the original modulus
and all its prime powers. It does not assume coprimality of \(g,q\).

## Why every integer edge combination fails as a separator

Let \(b\) be the actual prefix phase vector modulo \(g\).
The original divisibility gives \(Mb={\bf1}\pmod g\), including
the closing edge. For \(\ell=M^{\mathsf T}z\), \(z\in\mathbb Z^K\),
\[
        \ell\cdot b\equiv\sum_i z_i\pmod g,
        \qquad \ell\cdot x^*=\sum_i z_i\in\mathbb Z.         \tag{4}
\]
If \(0<x_0^*\le H\), \(0<x_i^*\le B\) for \(i>0\), then
\[
 \operatorname{dist}(\ell\cdot b,g\mathbb Z)
       \le\left|\sum_i z_i\right|
       \le H|\ell_0|+B\sum_{i=1}^{K-1}|\ell_i|.              \tag{5}
\]
Thus \(d=-\ell_0\), \(c_i=\ell_i\) cannot satisfy the proposed
strict separator. This holds with arbitrary support, coefficients
and cancellation, not just for two or three prefixes.

Sharper signed endpoints do not fix this mechanism. For any real
box or real polytope containing \(x^*\), the range of
\(\ell\cdot x\) contains the integer \(\ell\cdot x^*\).
By (4) that integer has the required phase. This statement concerns
one linear phase separation test; it does not say that the whole
polytope contains an integer point.

An explicit two-prefix version shows where the loss first occurs.
Split the cyclic word into \(U,V\) at length \(j\), with
\(s=\sum_{i<j}e_i\), and put
\(P=2^s,Q=3^j,P'=2^{A-s},Q'=3^{K-j}\). The two exact equations are
\[
 P x_j-Qx_0=\rho(U),\qquad
 P'x_0-Q'x_j=\rho(V).                                      \tag{6}
\]
The coefficient vectors \((-Q,P)\), \((P',-Q')\) have
determinant \(-\Delta\). Their integer span has index \(q\)
inside the two-coordinate annihilator modulo \(g\). Their phases,
and every integer combination of them, evaluate at the same rational
point \((x_0^*,x_j^*)\); (5) applies. Dividing a combination to
obtain an additional integral coefficient vector needs an actual
new class of the quotient (3).

Every successful separator whose real box contains \(x^*\) must
therefore lie in \(\mathcal L_g\setminus\mathcal R\), and in
particular requires \(q>1\). On the desired integral domain
\(q=1\), all of \(\mathcal L_g\) equals \(\mathcal R\).
This is a boundary of the proposed construction, not a proof that
the integral domain is empty. A new arithmetic argument forcing an
extra class would itself have to establish the missing denominator
deficit; lattice index and small real height do not force one.

## A separator that detects an already nontrivial denominator

The boundary can be tested positively without solving an integer
closest-vector problem. Suppose \(q>1\) and \(\gcd(q,g)=1\).
Set \(z_0=1\), take least residues
\[
 z_{i+1}=[2^{e_i}3^{-1}z_i]_q,\qquad
 \ell_i=\frac{2^{e_{i-1}}z_{i-1}-3z_i}{q},\qquad S=\sum_i z_i.
                                                                    \tag{7}
\]
The cyclic closure follows from \(q\mid\Delta\), so every
\(\ell_i\) is an integer. Also
\[
 \ell\in\mathcal L_g,\qquad
 \|\ell\|_1<\sum_i(2^{e_i}+3)=C,
 \qquad q(\ell\cdot b)\equiv S\pmod g.                     \tag{8}
\]
The first assertion uses invertibility of \(q\) modulo \(g\).
Furthermore
\[
 S\equiv3^{-(K-1)}\rho\pmod q.
\]
Since \(\rho/g\) is coprime to \(q\), the assumed
\(\gcd(q,g)=1\) makes \(S\) coprime to \(q\). In particular
\(q\nmid S\), so \(\ell\cdot x^*=S/q\) is not an integer:
this form is outside \(\mathcal R\).

Choose the centered integer representative \(t\) of
\(\ell\cdot b\pmod g\). Then \(qt=S+hg\) for an integer
\(h\ne0\), because \(q\nmid S\). Since \(0<S<Kq\),
\[
 \operatorname{dist}(\ell\cdot b,g\mathbb Z)=|t|
             \ge\frac{g-S}{q}>\frac gq-K.                  \tag{9}
\]
Thus, when \(H\le B\), the explicit inequality
\[
                             g/q>K+BC                       \tag{10}
\]
is sufficient for this form to separate the box.
It assumes \(q>1\); it supplies no bound forcing that assumption.
At \(q=1\), the least adjoint residue vector is zero and the
essential nondivisibility \(q\nmid S\) is unavailable.

For the literal
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725
word]] with decoration parameters 64 and 65, the exact checker
reconstructs all 24960 letters, rotates to the least rational state,
and obtains \(A=41600\). The original \(g\) has 40319 binary
digits and \(q\) has 1282. It checks \(\gcd(g,q)=1\),
\(6B^2<g\), the real box bounds, and (10), using exactly the
\(H,B\) of (3) in the box page. The constructed coefficient vector
has \(\ell^1\) norm 26575, with entries between \(-2\) and 7.
Its phase distance has 40317 binary digits, whereas the ceiling of
the certificate radius has 14846. Every comparison is an exact
integer or rational comparison, with no factorization or floating
point computation.

The witness is defined by the retained decoration parameters and
(7); the checker reconstructs and verifies the entire vector, both
modular pairings, the rational orbit and the strict inequality.
This demonstrates that the phase test can work. The word is already
known to have \(q>1\) and is outside \(\Omega\); excluding it
does not narrow the unrestricted integral complement.

## Post-mortem and remaining obligation

The bet was to use the small integer representatives to make unit
prefix carries produce a large inhomogeneous phase at low coefficient
cost. The height and exact-lifting parts survive. The attempted
two-prefix and general integer-edge constructions do not: (4)
keeps an integer phase value inside every real image interval.
Allowing more prefixes, larger coefficients, or signed interval
endpoints does not remove this obstruction within the same lattice.

The successful rational control is not a repair. Its decisive division
in (7) spends the nontrivial denominator that an integral exclusion
still has to prove. The argument is consistent with, and gives a
phase interpretation of, the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/cofactor_chain_boundary|single-invariant-factor
boundary]]; it does not reopen a cofactor-only induction or a symbolic
Gauss reduction.

The hardest whole-conductor link has not moved. Retrying the same
integer-combination family is unjustified by this proof. The box is
available to a different arithmetic estimate, but no such estimate
is constructed here. A proposed successor must retain the original
modulus and exact unit data and prove an additional inequality on
the integral complement; naming a nonzero class in (3) simply restates
the denominator deficit. Neither this failure nor the counterexample
to unbounded-exponent lifting rules out all nonlinear phase methods.
