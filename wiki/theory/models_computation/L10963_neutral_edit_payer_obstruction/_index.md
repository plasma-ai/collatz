---
name: theory/models_computation/L10963_neutral_edit_payer_obstruction
title: "Neutral edits exclude permutation-layer natural payers"
desc: "Bounded diagonal-neutral edits, Kneser sumsets and ordinary ancestors exclude permutation layers under precise edit-density hypotheses."
tags: []
sources: []
id: "L10963"
statement: "Let f be a finite nonnegative integer binary matrix reader with k+1 upper triangular layers, finite diagonal word semigroups, and limsup G_U(L)/L^k>0, k>=1, where G_U is the maximum on odd units of length at most L. If some fixed block width permits every block to be replaced by a different block with identical products on every diagonal layer, then f is not an all-unit Collatz payer. In particular no such payer has permutation diagonal components, at any polynomial degree. A uniform positive density of editable blocks in near-maxima, or in their literal ancestors of uniformly bounded length overhead, is also sufficient. No unconditional extension to arbitrary finite noninvertible diagonal monoids is asserted."
status: "proved"
tier: 0
depends_on: ["L10962"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:09:55Z
---

# Neutral edits exclude permutation-layer natural payers

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10963_neutral_edit_payer_obstruction/_proof|_proof]]: The neutral-edit obstruction, its permutation specialization, and its exact noninvertible boundary.

[[theory/models_computation/L10963_neutral_edit_payer_obstruction/evidence/_index|evidence/]]: Exact arithmetic checks, finite coverage, replay command and limitations.

***

**Dependency role.** [[theory/models_computation/L10962_uniform_ancestor_steering/_index|L10962 supplies the uniform-steering telescoping contradiction]].

The additive input is [[../library/devos_2014_kneser_addition/_index|Kneser's published addition theorem]], consumed at its recorded statement-checked standing.

**Standing.** Author-recorded, tier 0. No independent adversarial
examination or formal verification is claimed. Finite checks have exactly
the scope described on the evidence page; the asymptotic conclusions rest
on the written argument and its explicit premises.

The [proof](_proof.md) is self-contained apart from explicitly named
published inputs. The [evidence page](evidence/_index.md) gives the replay
command and finite scope.

## Roadmap

The stated result is closed at author standing. It does not settle C.
[[theory/models_computation/L10967_finite_natural_binary_payer_obstruction/_index|L10967 supplies the general finite-binary obstruction at author standing]]
by combining bounded junction edits with shrinking editable density. It
does not assert uniform editable density for an unedited arbitrary word.
The unrestricted payer and survivor obligations are kept in
[[research/models_computation/correlated_arithmetic_readouts|the whole-integer sketch]].
