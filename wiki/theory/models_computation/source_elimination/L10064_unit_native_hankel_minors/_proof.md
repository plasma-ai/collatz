---
name: theory/models_computation/source_elimination/L10064_unit_native_hankel_minors/_proof
desc: "Arbitrarily large Hankel matrices of finite native ceiling carries have odd determinants, including all three specified block languages."
tags: []
sources: []
created: 2026-10-28T22:00:38Z
updated: 2026-10-28T22:00:38Z
---

# theory/models_computation/source_elimination/L10064_unit_native_hankel_minors/_proof

Put L=2k-1 and prescribe c_i=c0+1_(i=k-1). Define

    C_L=sum_(i=0)^(L-1)c_i*p^(L-1-i)*q^i,
    u_0=-C_L*(p^L)^(-1) mod q^L.

Choose an arbitrarily large positive representative of this residue.
Reducing the final divisibility modulo q^m, for each m<=L, and
canceling the unit p^(L-m), proves p^m*u_0+C_m is divisible by q^m.
Thus every intermediate state in the recurrence is integral. It is
positive and strictly increasing. Since 0<=c_i<q, its next state is
exactly ceil(p*u_i/q). This proves the full finite native word,
not merely its last endpoint.

Let J be the reversing k-by-k permutation matrix and let 1 be the
all-ones vector. The Hankel matrix is J+c0*11^T. Since J*1=1,
its determinant is det(J) times det(I+c0*11^T), namely

    (-1)^(k*(k-1)/2)*(1+c0*k).

It is odd because c0 is even. At c0=0 it is precisely+1 or-1.
This refutes any assertion of growing 2-adic determinant divisibility
or bounded matrix rank that uses finite native integrality alone.

For the three parameter choices, the literal shortcut coordinates are
x=2u-5, x=36u+31 and x=128u-17. Choosing the positive representative
large enough makes x positive too. Their two native blocks are,
respectively,110/101,1110110/1101110 and11110111000/11110110100.
The corresponding affine block formulas are stated in
[[research/models_computation/native_quotient/_arithmetic_survivors|the native coordinate table]].
The exact checker verifies all these literal letters and endpoints
for k=1,...,24 in each language.

The positive starting integer varies with k. This says nothing about
whether a determinant estimate eventually holds after a threshold
depending on one fixed original, conditional on its infinite survival.
That quantifier is the unresolved input of the
[[research/models_computation/native_quotient/_carry_analytic_gap|analytic repair]].
