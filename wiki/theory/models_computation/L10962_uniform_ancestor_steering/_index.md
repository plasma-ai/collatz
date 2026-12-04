---
name: theory/models_computation/L10962_uniform_ancestor_steering
title: "Uniform ancestor steering excludes a natural payer"
desc: "A telescoping length-cap inequality removes maximum regularity, with exact popcount steering and guarded inverse paths."
tags: []
sources: []
id: "L10962"
statement: "Let f be natural-valued on positive odd units, let S(n)=oddpart(3n+1), and set G(L)=max{f(n):1<n<2^L, n odd, 3 does not divide n}. Suppose limsup G(L)/L^k>0 for an integer k>=1. If a constant B independent of s exists such that for unbounded positive integer s and every sufficiently large L there is a target y with f(y)>=G(L)-B L^(k-1) and a nonempty literal unit ancestor path n to y satisfying len(y)<=L and len(n)<=L-s, then f cannot satisfy f(n)>=f(S(n))+1 on every nonhalted odd unit. The sufficient steering hypothesis holds for each positive-degree polynomial popcount reader with nonnegative binomial coefficients."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:42:20Z
---

# Uniform ancestor steering excludes a natural payer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10962_uniform_ancestor_steering/_proof|_proof]]: Uniform shrinkages, literal inverse paths, popcount construction, and the precise failure of rigid-gate edits.

[[theory/models_computation/L10962_uniform_ancestor_steering/evidence/_index|evidence/]]: Exact arithmetic checks, finite coverage, replay command and limitations.

***

**Standing.** Author-recorded, tier 0. No independent adversarial
examination or formal verification is claimed. Finite checks have exactly
the scope described on the evidence page; the asymptotic conclusions rest
on the written argument and its explicit premises.

The [proof](_proof.md) is self-contained apart from explicitly named
published inputs. The [evidence page](evidence/_index.md) gives the replay
command and finite scope.

## Roadmap

The stated result is closed at author standing. It does not settle C.
The remaining payer, noninvertible-context and complete-cone obligations
are kept in [[research/models_computation/correlated_arithmetic_readouts|the whole-integer construction sketch]].
