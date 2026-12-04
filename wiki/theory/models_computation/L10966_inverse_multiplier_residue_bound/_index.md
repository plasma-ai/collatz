---
name: theory/models_computation/L10966_inverse_multiplier_residue_bound
title: "Inverse multiplier contraction has an exponential residue bound"
desc: "Exact inverse-word congruences yield a Haar union bound, without a bit-length or specified-orbit conclusion."
tags: []
sources: []
id: "L10966"
statement: "A positive valuation vector of length j and total A determines exactly one initial unit class modulo 3^j for an integral inverse path; the last ancestor may be divisible by three. Vectors with total at most H therefore occupy unit measure at most (3/2)*3^(-j)*binomial(H,j). For 1<lambda<2 and beta=3^(lambda-1)/(2^lambda-1)<1, the normalized Haar measure of 3-adic units admitting any finite inverse path of multiplier at most 2^(-s) is at most (3/2)*beta/(1-beta)*2^(-lambda*s). Every finite vector has arbitrarily large ordinary positive realizations. This is a multiplier bound, not a bit-length-shrink equivalence or an exclusion of a specified ordinary integer."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T09:05:41Z
---

# Inverse multiplier contraction has an exponential residue bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10966_inverse_multiplier_residue_bound/_proof|_proof]]: Exact inverse-word congruences yield a Haar union bound, without a bit-length or specified-orbit conclusion.

[[theory/models_computation/L10966_inverse_multiplier_residue_bound/evidence/_index|evidence/]]: Replay command, exact finite inputs, coverage and limitations.

***

**Standing.** Author-recorded, tier 0. No independent adversarial
review or formal verification is claimed. Finite computations have the
explicit scope below; they do not establish an unbounded density theorem.

**Use and limitation.** [[research/models_computation/correlated_arithmetic_readouts|The natural-payer construction sketch]] needs literal near-maximal ancestors. This measure bound does not supply their neutral-edit density or their bounded binary-length overhead.

The [proof](_proof.md) states the argument and its limits. The
[evidence page](evidence/_index.md) gives the complete finite replay.

## Roadmap

The stated result is closed at author standing; nothing in it is open.
