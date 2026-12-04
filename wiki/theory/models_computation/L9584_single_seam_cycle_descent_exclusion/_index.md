---
name: theory/models_computation/L9584_single_seam_cycle_descent_exclusion
title: "L9584: source-size exclusion of a single seam"
desc: "A smaller integer cycle cannot retain a complete positive unit source word; the terminal insertion divisor fails for every r under the source hypothesis."
tags: []
sources: []
id: L9584
statement: "Suppose a positive integer unit shortcut cycle has a displayed word w of length p, k odd letters and complete maximum M. A distinct positive integer cycle of complete maximum below M cannot contain any rotation of w as a contiguous factor. More generally any common factor of length h satisfies h<=H=floor(log2(M-1)); a single-window replacement must therefore replace at least p-H source letters. For k>=103 it must replace at least k-ceil(log2(540 k^14))+1 letters. If the source is nonterminal with minimum X, Q=2^p, A=3^k and D=Q-A, then for every r>=1, D_r=4^r Q-3^r A does not divide D(X-1). This is a conditional exclusion, not a counterexample to the universally quantified selector."
status: proved
tier: 0
depends_on: [L9583, L5210, L5202]
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# L9584: source-size exclusion of a single seam

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9584_single_seam_cycle_descent_exclusion/_proof|_proof]]: Dyadic spacing and a whole-divisor inequality exclude complete-word descent, while quantifying the required replacement window.

***

**Standing.** Author-recorded, dependent on
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583's qualified size estimate]].
The [proof](_proof.md) uses the ordinary-integer progression of
[[theory/models_computation/L5210_seam_lattice_height_region/_index|L5210]]
and gives a second argument directly for the divisor in
[[theory/models_computation/L5202_terminal_word_insertion/_index|L5202]].
No existing claim is promoted.

If C(w) says that w is a nonterminal positive unit integer cycle and
I(w,r) is the insertion divisor condition, the conclusion is
C(w) implies that I(w,r) fails for every r. The requested universal
supplier C(w) implies that some I(w,r) holds remains open and
equivalent to L526: both statements can hold vacuously. No actual
nonterminal positive unit source is supplied here.

## Verification

Read the proof and L9583's finite/tail estimate. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/_index|whole-word construction study]]
retains exact offset certificates, native controls and a repair which
changes a long factor. Run its `evidence/main.py` from the repository
root. Finite negative examples are not the all-r proof.

## Roadmap

- [x] Complete-source factor exclusion and necessary edit-length bound.
- [x] Direct all-r divisor exclusion with the logical scope explicit.
- [ ] A full-modulus, height-valid long-window supplier for unit sources.
