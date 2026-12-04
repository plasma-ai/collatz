---
name: theory/models_computation/L9911_native_hankel_minors/_proof
title: "Proof: Carry Hankel minors have superexponential native examples"
desc: "Finite-field binary words produce large exact difference minors on literal positive finite block paths."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Proof: Carry Hankel minors have superexponential native examples

***

Write c=(N+1)/4 and b=(N+1)/2. The sum of epsilon over the nonzero
field elements is b. For a nonzero cyclic shift s, the linear forms
Tr(x), Tr(g^s x) are independent over F_2: neither is zero and they are
unequal, since g^s!=1 and the trace pairing is nondegenerate. Thus both
are 1 on exactly c field elements. Zero contributes to neither count.

Let E be the N by N circulant of epsilon. The correlations give

```text
E E^T=c(I+J),             |det E|=b*c^((N-1)/2).
```

If P is a cyclic shift permutation, D=E(P-I) is, up to orientation, the
circulant of delta. The rank of P-I is N-1 and its cofactors have absolute
value one, as deletion of one row and column leaves the directed cycle
incidence matrix with a unique spanning chain. Equivalently a direct
triangular elimination computes these cofactors. Its adjugate is a signed
all-ones matrix. Since E has row and column sum b,

```text
adj(D)=adj(P-I)adj(E)= plus or minus (det(E)/b) J.
```

Every maximal minor of D therefore has absolute value c^((N-1)/2).
Reversing columns of the full circulant gives the Hankel indexing i+j;
all maximal minors keep their absolute values. This proves the formula.
The nonzero delta values automatically alternate signs, so that additional
carry condition does not eliminate the examples.

For the prefix d of length 2N, write q^(2N)t'=p^(2N)t-D_d.
The integer p=243 is invertible modulo q^(2N), q=128. The least positive
representative t=D_d*(p^(2N))^(-1) modulo q^(2N) realizes the entire word.
Its first residue is 19 or 88 modulo 128, hence it is nonzero and positive.
Every block increases t. The stated native boundary n=36t-5 gives the
literal seven-step words, with all halt guards retained. The matrix entries
needed for the minor occur within this finite prefix. No infinite ordinary
periodic realization is asserted.

Finally, for m=N-1 the m-th root of the displayed determinant is
sqrt((N+1)/4), which is unbounded. This excludes every word-uniform
exponential minor bound. These sources grow with the prescribed word;
a restriction tying prefix length to a much smaller actual source is not
contradicted by the construction.


## Verification record

Author-recorded argument with exact finite checks under the
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|shared evidence contract]]. No independent
examination, formal verification, or all-input clock floor is asserted.
