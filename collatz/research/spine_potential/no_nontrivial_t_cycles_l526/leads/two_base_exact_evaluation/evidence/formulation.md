---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence/formulation
title: Formulation fixed before probing
desc: |
  The exact formulation probed: the channelized q-Lucas law versus the
  scalar and visible-affine instantiations, with both controls named.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Formulation fixed before probing

***

Original survey lead: compute toy fiber vectors and phase ledgers, verify a
classical no-3 q-Lucas/CSP control, then look for an exact `(2,3)`-deformed
periodicity/reduction law; absence kills only the crude “visible toy law.”

Because “any law” is not falsifiable, the tested crude version is fixed as
two precise statements.

1. **Scalar one-period block law.**  At each modulus
   `m in {13,139,101,431}`, let `r=ord_m(2)`.  Splitting an `(a+r,k)`
   subset after `a` gives the exact no-3 convolution
   `B(a+r,k)=sum_{j+l=k}(B(a,j)+2^a B(r,l))` on residue multisets.  Test
   whether the same scalar law holds for the true carry fibers `C`.
   Independently verify the defining deformed law with the necessary channel
   twist `3^l C(a,j)+2^a C(r,l)`.  Domain:
   `0<=a<=4`, `0<=k<=4` wherever defined, at all four moduli.
2. **Exact phase-ledger symmetry.**  At the full toy cells `(K,A)` equal
   `(5,8),(7,11),(3,7),(4,9)`, search exhaustively for a nonidentity affine
   stabilizer `t -> 2^j t+b` of the complete carry multiplicity vector.
   Such a stabilizer would yield an exact Fourier phase relation along the
   2-dilation orbit.  Also record the zero-fiber count; the inhabited
   `(7,11)` twin must remain positive.

Failure of the scalar law plus absence of nontrivial stabilizers falsifies
this crude visible-law instantiation only.  It cannot rule out a channelized,
nonlocal, or corner-specific congruence law; re-entry requires such a law to
be stated and proved rather than fitted.

