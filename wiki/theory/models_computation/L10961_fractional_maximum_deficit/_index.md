---
name: theory/models_computation/L10961_fractional_maximum_deficit
title: "Polynomial reader maxima with a fractional-order deficit"
desc: "Explicit cubic natural readers refute a universal quadratic remainder, including a reader with permutation layers."
tags: []
sources: []
id: "L10961"
statement: "There are finite nonnegative integer binary matrix readers whose maxima over odd units 1<n<2^L are L^3/192-Theta(L^(7/3)) and L^3/24-Theta(L^(7/3)), respectively. The second reader has four two-state permutation diagonal layers. Consequently the universal next-order formula G(L)=c L^k+O(L^(k-1)) is false even for polynomial readers with complete permutation components. Neither reader is asserted to pay Collatz edges."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:42:20Z
---

# Polynomial reader maxima with a fractional-order deficit

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10961_fractional_maximum_deficit/_proof|_proof]]: Finite natural constructions, exact integral identity, and matching fractional-order bounds.

[[theory/models_computation/L10961_fractional_maximum_deficit/evidence/_index|evidence/]]: Exact arithmetic checks, finite coverage, replay command and limitations.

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
