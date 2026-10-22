---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/unit_forcing_tests
title: "Minimum numerators and unit-translation commutators"
desc: |
  A polynomial lower bound for an actual integral minimum would suffice,
  but its reduced-numerator extension has an exact rational countercontrol.
  Unit-translation commutators retain the forcing constant while producing
  only powers of the original conductor or an orbit difference.
tags: []
sources: []
created: 2026-10-21T01:01:14Z
updated: 2026-10-21T01:01:14Z
---

# Minimum numerators and unit-translation commutators

***

These author-recorded arguments by Plasma AI test two possible repairs
of the [unit-gap cofactor attempt](unit_gap_cofactor.md). Neither supplies
the missing integral-specific estimate. All original-gcd, sign and
exception conventions remain those of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]].

## A sufficient polynomial minimum, still unproved

On an actual positive odd cycle, let \(m=\min_i x_i\), and retain
\(K,A,\Delta=2^A-3^K\) and \(g=\gcd(\Delta,\rho)\).
The exact positive unit equations give
\[
 L=A\log2-K\log3
   =\sum_i\log\left(1+\frac1{3x_i}\right),\qquad
 \frac g{2^A}=\frac\Delta{2^A}<L<\frac K{3m}.       \tag{1}
\]
The qualified width consequence of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
as derived in the combined sketch, is
\[
 \frac\Delta{2^A}>\frac1{1024K^{14}},\qquad
                       m<\frac{1024}{3}K^{15}.     \tag{2}
\]
Thus a theorem on the actual surviving integral domain asserting
\[
                  m\ge K^{16}\qquad(K\ge342)       \tag{P}
\]
would suffice: (1) would give \(g<2^A/(3K^{15})\), contrary
to (2). The threshold is just \(342>1024/3\); it is not a
threshold proved by a new minimum theorem. A lower-bound theorem
beginning only at a larger \(K_0\) would leave the remainder below
\(\max(K_0,342)\).

**(P) is unproved.** It is eventually weaker than the exponential
trial inequality on the cofactor page, but not pointwise weaker at
every small period. Changing that consumer does not construct a method
for proving either bound. L328 retains Rhin's source-proof qualification.
The remainder is closed only if the combined sketch's qualified Hercher
JIS Corollary 24/Table 1 all-\(m\) floor is consumed, with its source
proof and computation still unverified. Otherwise it remains owed.
The fixed-defect theorem is not a premise of (1)--(2).

## The reduced numerator cannot replace the integer minimum

The following finite recipe defines a rational countercontrol. Start
\(a_0=1\) and iterate
\[
 e_i=v_2(3a_i+9829),\qquad
 a_{i+1}=\frac{3a_i+9829}{2^{e_i}},                 \tag{3}
\]
stopping at the first repeated state. Exact reconstruction gives a first
return to 1, with
\[
 K=777,\quad A=1524,\quad \gcd(K,A)=3,\quad
 \min_i a_i=1,\quad \max_i a_i=4122737,\quad
 \max_i e_i=16.                                   \tag{4}
\]
All states before the return are distinct positive odd integers and are
coprime to 9829. The exponent word is checked explicitly to be primitive.
Its literal numerator and conductor satisfy
\[
 \Delta=9829\rho>0,\qquad
 g=\gcd(\Delta,\rho)=\rho,\qquad q_w=\Delta/g=9829. \tag{5}
\]
The binary lengths of \(g,\Delta\) are respectively 1511 and 1524.
In particular this is a strict cell \(K<A<2K\), not a word at the
trivial boundary.

The rational rows \(x_i=a_i/9829\) satisfy the exact plus-forcing-one
equations, including the cyclic endpoint. Their reduced numerators
satisfy (3), whose forcing is 9829. Their least numerator 1 violates
the proposed extension of (P) to all positive rational words at
\(K\ge342\). The original modulus is \(g\), not \(\Delta\),
and the carrier's torsion coordinate cannot be omitted.

This witness is not an integral survivor. It does not refute (P),
a rational version requiring \(\min x_i\ge1\), or an eventual
numerator statement with an arbitrary larger starting threshold.
No infinite family is inferred from this one orbit. The recipe and
every exact check in (3)--(5) are retained in
`evidence/util/affine_trace.py`; no discovery log is needed.

**Post-mortem.** A small reduced numerator can coexist with a long
primitive word and a nearly full original gcd. The missing hypothesis
is exact denominator one, not polynomial primitivity or a larger finite
census. Moving the cutoff past this witness would not supply an
integral mechanism. The asymptotic
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725
control]] separately rules out bounded normalized height and a
subexponential denominator as substitutes for integrality.

## Commuting the full return with a literal unit translation

At cut \(i\), write the rational affine monodromy and unit translation
as
\[
 U_i=\begin{pmatrix}\lambda&t_i\\0&1\end{pmatrix},\quad
 \lambda=\frac{3^K}{2^A},\quad t_i=\frac{\rho_i}{2^A},\qquad
 V(s)=\begin{pmatrix}1&s\\0&1\end{pmatrix}.
\]
These are ordinary rational matrices; no field structure on the complete
carrier is assumed. With \([C,D]=CDC^{-1}D^{-1}\), direct multiplication
gives
\[
 [U_i,V(s)]=V((\lambda-1)s),\qquad
 [U_i,V(1)]=V(-\Delta/2^A).                        \tag{6}
\]
Consequently \(r\) nested commutators give exactly
\[
                         V((-\Delta/2^A)^r).       \tag{7}
\]
The degree is \(r\) in \(\lambda-1\), the reduced denominator is
\(2^{Ar}\), and the numerator is \((-\Delta)^r\), since
\(\Delta\) is odd. On the integral domain the numerator is
\((-g)^r\) itself. Clearing denominators thus gains no saving
over the original binomial \(2^A-3^K\), however small the real
translation in (7) might be. At \(q_w>1\), (7) is still only
a \(\Delta\)-identity and does not detect \(\rho\).

Two cuts retain the word dependence, but give
\[
 [U_i,U_j]
   =V\left(\frac{\Delta(\rho_i-\rho_j)}{2^{2A}}\right).
                                                               \tag{8}
\]
At an integral word, \(\rho_i=\Delta x_i\), so after removing
the known conductor square the new factor is \(x_i-x_j\).
No additional divisibility is supplied. All these commutators are
translations and therefore commute with one another.

**Post-mortem.** The unit translation is explicit in (6), but the
operation discards the special word numerator immediately. Nesting
raises multiplicity and denominator cost together. The two-cut repair
recovers only an orbit difference. These exact constructions fail;
this is not a prohibition on all nonlinear or noncommutative operations.
A replacement must use word-dependent arithmetic before this loss.
The [finite-quotient trace attempt](affine_trace.md) tests such a
replacement, keeping the unit translation inside every word operator.
