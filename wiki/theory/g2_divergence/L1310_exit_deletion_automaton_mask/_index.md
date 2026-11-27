---
name: theory/g2_divergence/L1310_exit_deletion_automaton_mask
desc: |
  Finite-state zeroing restores guarded value comparisons after two
  explicit exit-removal stages of the prefix-labelled mod-8 system.
  A 33-dimensional natural interpretation shows why the unmasked
  residual automaton need not have polynomial growth.
tags: []
sources: []
id: L1310
statement: |
  Let R be the 163-rule incoming-prefix-modulo-16 labelling, with a
  residue-labelled right marker, of the 13-rule system T7 defined in
  the proof. Write E0={fR@7,fR@15}, E1={fR@14,fftR@1,fftR@5,
  fftR@9,fftR@13}, R0=R\E0 and R1=R\(E0 union E1). Put
  H0={n>=1:n=7 mod 8} and H1=H0 union {n>=1:n=14 mod 16}.
  Scalar monotone natural affine interpretations weakly orient R
  and R0 while strictly orienting exactly E0 and E1, respectively.
  For j=0,1 and every natural affine matrix interpretation J weakly
  orienting Rj, let V(n) be the first coordinate of the interpreted
  canonical labelled numeral at zero. Then Wj(n)=V(n)[n not in Hj]
  is computed by a finite ordinary nonnegative-integer digit automaton
  and Wj(T(n))<=Wj(n) for every n>=9 with n not equal to 7 mod 8.
  There is a monotone natural affine interpretation of dimension 33
  that gives equality on all 161 rules of R0 and has
  V(n)=1+n[n=7 mod 8]. Its canonical prefix-state automaton, even
  after zeroing multiples of 3, has a relevant digit loop of weight 2.
  Thus weak orientation of R0 does not force polynomial growth in
  binary length for the unmasked canonical value on numbers prime
  to 3. [map: shortcut T; arithmetic: ordinary sum-product]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T10:50:44Z
updated: 2026-10-24T10:50:44Z
---

# theory/g2_divergence/L1310_exit_deletion_automaton_mask

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1310_exit_deletion_automaton_mask/_proof|_proof]]: Exact residual rule systems, scalar exit interpretations, the
canonical-value mask and a fully specified natural matrix witness
with a relevant expanding loop.

[[theory/g2_divergence/L1310_exit_deletion_automaton_mask/evidence/_index|evidence/]]: Exact reconstruction of all labelled rules and the two scalar
removal stages, the dimension-33 matrix witness, finite matched
segments, guarded-chain identities and sign-correct cycle controls.

[[theory/g2_divergence/L1310_exit_deletion_automaton_mask/regular_set_extension|regular_set_extension]]: A sufficient regular-set condition for transporting residual
matrix values to guarded automata, its finite-halt-layer examples,
and the unproved obligation for arbitrary later removals.

***

The [proof](_proof.md) gives the complete rule catalogue, the two scalar
interpretations, the finite-state mask and the explicit matrix witness.
All assertions have elementary author-recorded proofs. The
[finite checks](evidence/_index.md) reconstruct the matrices and compare
every rule entry exactly.

The result separates a residual interpretation from the value automaton
to which a growth theorem might apply. Zeroing a regular set can remove
relevant growing components. Relevance must be computed again after the
mask; the unmasked lift can have exponential growth.

The conventions for natural affine interpretation and strict comparison
are those of
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule's ordinary-matrix method]].
The proof derives the comparison rules it needs. No theorem of the
unrefereed Nashida preprint is a premise of this claim.

This proves neither termination nor a general matrix barrier. Applying a
small-value theorem after masking requires that theorem with its full
hypotheses and a witness family on which the mask leaves the values
unchanged. For further rule deletions the
[regular-set criterion](regular_set_extension.md) states a sufficient
condition, without asserting that every removal stage satisfies it.

## How to verify

Read the proof and, from the repository root, run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L1310_exit_deletion_automaton_mask/evidence/main.py
```

## Standing

Proved, tier 0: author-recorded. No independent verification or Lean
formalization is asserted. The finite checks verify the complete matrix
catalogue and stated samples; they do not verify an asymptotic natural
automaton barrier.

## Roadmap

The stated mask and counterexample have no remaining obligation.
Induction over arbitrary later removal stages requires the regular-set
criterion or a different extension argument.
