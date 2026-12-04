---
name: theory/models_computation/L10967_finite_natural_binary_payer_obstruction
title: "No finite natural binary Collatz payer"
desc: "An author-level obstruction to every finite nonnegative-integer binary matrix payer, including noninvertible diagonal monoids."
tags: []
sources: []
id: "L10967"
statement: "There are no finite nonnegative-integer binary matrices M_0,M_1 and nonnegative-integer end vectors alpha,beta whose canonical LSB-first scalar series f satisfies f(1)=0 and f(n)>=f(oddpart(3n+1))+1 for every ordinary odd positive n>1 not divisible by 3. The dimension and all regular gates absorbed into the representation are arbitrary."
status: "proved"
tier: 0
depends_on: ["L10951", "L10956", "L10963", "L10964"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:09:55Z
---

# No finite natural binary Collatz payer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10967_finite_natural_binary_payer_obstruction/_proof|_proof]]: Capped degree layers, residue-preserving junction edits, exact rational strips and shrinking-density telescoping.

[[theory/models_computation/L10967_finite_natural_binary_payer_obstruction/evidence/_index|evidence/]]: Exact junction, residue-tag, sparse-steering and rational-strip checks; their finite scope and replay command.

***

**Standing.** Proved at author-recorded tier 0, relative to the named
retained results and published premises. No independent adversarial review
or formal verification is claimed. This is a representation barrier, not a
solution or refutation of the Collatz conjecture.

**Conventions.** For an odd positive integer n let S(n)=oddpart(3n+1), and
let U be the odd positive integers not divisible by three. If the canonical
binary digits of n are d_0,...,d_(L-1), in least-significant-first order,
then f(n)=alpha M_(d_0)...M_(d_(L-1)) beta. The finite dimension is arbitrary;
all matrix and end-vector entries are nonnegative integers. Regular gates
may already be absorbed into the representation.

**Dependency roles.**
[[theory/models_computation/L10956_zero_exponent_natural_payers/_index|L10956 forces polynomial product growth under payment]],
through its author-recorded L10954 dependency.
[[theory/models_computation/L10963_neutral_edit_payer_obstruction/_index|L10963 supplies the neutral-edit estimate and the Kneser additive-basis consequence]].
[[theory/models_computation/L10964_periodic_family_ancestor_regularization/_index|L10964 supplies finite-monoid rigid-language confinement]];
its fixed-family ancestor theorem is not required.
[[../library/weber_seidl_1991_degree_ambiguity/_index|Weber-Seidl's published polynomial-ambiguity criterion]]
supplies integer capped entry degrees and pumping lower bounds, with the
distinct-state condition retained and the converse imported.
[[../library/devos_2014_kneser_addition/_index|The published Kneser theorem behind L10963]]
is used at its recorded statement-checked reading depth.

The [argument](_proof.md) refines the diagonal monoid by a finite mod-3
value/power tag. A neutral edit at a long run's upper junction then preserves
the ordinary unit class while bounding its 3-adic cancellation. Bounded
literal inverse depth exposes a long editable window. If all low-period
runs are short, the decreasing editable density still gives an edit-cost
to shrinkage ratio tending to zero. Telescoping contradicts the positive
polynomial growth degree without assuming a next-order asymptotic expansion.

**Scope.** [[theory/models_computation/L10951_complete_double_odd_product/_index|L10951's arithmetic closure]]
places its scalar coupled natural readouts inside the excluded class;
complete paying cones for such a readout would certify the impossible payer.
The theorem does not decide any finite sample cone, supply an infinite
ordinary survivor, or exclude arbitrary ternary, signed or unbounded-memory
representations. The unrestricted natural payer remains equivalent to the
whole Collatz conjecture.

## Roadmap

The representation obstruction is closed at author standing. Independent
whole-argument scrutiny and its dependency interfaces remain outstanding.
The [finite evidence](evidence/_index.md) checks only its declared instances.
[[research/models_computation/correlated_arithmetic_readouts|The whole-integer sketch]]
keeps the unrestricted payer and the three survivor exclusions open.
