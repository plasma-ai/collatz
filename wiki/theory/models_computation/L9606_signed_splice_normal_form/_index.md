---
name: theory/models_computation/L9606_signed_splice_normal_form
title: "L9606: full-modulus signed splice and maximum-cut normal form"
desc: "Seed-independent integrality and exact phase bounds describe every smaller positive-offset cycle, without supplying a target word."
tags: []
sources: []
id: L9606
statement: "For the shortcut map T_d(x)=x/2 on even integers and (3x+d)/2 on odd integers, with odd positive d, let R:m->n be a nonempty proper arc of one ordinary positive source cycle of maximum M, with data (a,s,q), and let an odd-start word U have data (A,S,Q). Put Delta=qQ-aA>0 and J=Qm-An-dS. Then Delta*n-aJ=dS_UR, and Delta|J is equivalent to ordinary integrality of the fixed cycle of UR. For h=J/Delta, its start and retained entry are Z=n-ah and m'=m-qh; every phase is C_j-B_jh with B_j>0, giving the exact strict interval max_j((C_j-M)/B_j)<h<min_j(C_j/B_j). For any ordinary literal prefix U:y->c, E=q(n-y)-a(m-c) satisfies QE=Delta(n-y)-aJ, and, when Delta|J, the integer seed shift is t=E/Delta=(Z-y)/Q, of either sign. Every smaller positive integer target cycle occurs with R=0 from the source maximum M to M/2 and U its word at its odd minimum z with the final zero removed; then h=M/2-z>0. This normal form asserts coverage, not existence or preservation of minimum seed cost. At unit offset nonterminality is exactly exclusion of rotations of powers of 10."
status: proved
tier: 0
depends_on: [L9604]
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:34:52Z
---

# L9606: full-modulus signed splice and maximum-cut normal form

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9606_signed_splice_normal_form/_proof|_proof]]: The source arc identity yields the whole target divisor; denominator persistence gives native parities, and a maximum cut covers every smaller target.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) extends the
positive seed-shift subfamily in
[[theory/models_computation/L9604_preterminal_splice_lattice/_index|L9604]]
to arbitrary signed seed shifts with an explicit nonterminality check.
The two signs, h and t, are different conditions.

The normalization retains every possible smaller output cycle. It does not
construct one from the complete source equation. The source-dependent choice
of U remains available; eliminating source labels from the acceptance formula
does not prove that such a choice is impossible.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/_index|Signed selection]]
states the unresolved consumer and supplier, and its
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/evidence/_index|exact evidence]]
replays both signs, all output phases and the native controls.

## Roadmap

The decoder and coverage statement are proved as author work. Universal
nonterminal unit-source selection remains open and target-equivalent.
