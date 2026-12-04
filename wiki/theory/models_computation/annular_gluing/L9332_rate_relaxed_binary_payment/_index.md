---
name: theory/models_computation/annular_gluing/L9332_rate_relaxed_binary_payment
title: "Stopped binary payment with an arbitrary positive clock rate"
desc: "Any positive uniform source-clock rate funds the stated stopped binary path, with no automatic renewal."
tags: []
sources: []
id: "L9332"
statement: "Assume c>0 and integer N_0>=0 such that every legal binary native word of length L>=N_0, in the 243/128 dictionary y=106 modulo 115 with positive integer source y, satisfies y+1>2^(cL). For a positive odd original m>=3 set J=floor(log2 m), Ncap=max(N_0+1,2+floor(log2(128(m+3)+1)/c)) and K=3(m+3)+45(Ncap+1)+8J+12. Parse the actual odd orbit into blocks 12112 or 11212 until its first incompatible odd edge, then follow its maximal falling tail and at most one valuation-1 edge, stopping at 1 if reached. This stopped path is finite and, at every prefix s in it, H_s=K-s-8floor(log2 n_s) satisfies H_s>=x_s(n_s+1), where x_s=2^A_s/3^s. Thus L9283 pays that stopped domain from one original bank; no later renewal is asserted."
status: "proved"
tier: 0
depends_on: ["L9283", "L9316"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Stopped binary payment with an arbitrary positive clock rate

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9332_rate_relaxed_binary_payment/_proof|_proof]]: Exact argument, dependency roles, controls and limits of the stated result.

***

Assume c>0 and integer N_0>=0 such that every legal binary native word of length L>=N_0, in the 243/128 dictionary y=106 modulo 115 with positive integer source y, satisfies y+1>2^(cL). For a positive odd original m>=3 set J=floor(log2 m), Ncap=max(N_0+1,2+floor(log2(128(m+3)+1)/c)) and K=3(m+3)+45(Ncap+1)+8J+12. Parse the actual odd orbit into blocks 12112 or 11212 until its first incompatible odd edge, then follow its maximal falling tail and at most one valuation-1 edge, stopping at 1 if reached. This stopped path is finite and, at every prefix s in it, H_s=K-s-8floor(log2 n_s) satisfies H_s>=x_s(n_s+1), where x_s=2^A_s/3^s. Thus L9283 pays that stopped domain from one original bank; no later renewal is asserted.

## Scope and verification

The [proof](_proof.md) is author-recorded, tier 0.
No independent review or Lean warrant is claimed. The
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/_index|exact witness checks]] preserve their finite scope;
they do not establish a uniform comparison-cost bound or Collatz termination.

## Roadmap

The stated proposition is closed at author-recorded scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/_index|The cofinal comparison supplier and whole-bank sketch]]
remain open at the gaps stated there.
