---
name: theory/models_computation/annular_gluing/L12833_low_complexity_stopped_payment
title: "Stopped payment for low-complexity binary bodies"
desc: "The finite repeat clock funds one initial low-complexity binary body, its exit, falling tail and at most one rise."
tags: []
sources: []
id: "L12833"
statement: "Let m>=3 be an odd positive Collatz original. Parse its actual odd orbit into maximal initial blocks 12112 and 11212 of valuations of 3n+1, labelled 1 and 0 respectively. Suppose every finite prefix w of this block-digit word satisfies p_w(h)<=h+1 for each 1<=h<=len(w). Put J=floor(log2 m), Ncap=max(5,2+floor(log2(128(m+3)+1))) and K=3(m+3)+45(Ncap+1)+8J+12. The initial body is finite. Follow its first incompatible odd edge, then its maximal falling tail and at most one following valuation-1 edge, stopping at 1 if reached. At every prefix t of this stopped path, K-t-8floor(log2 n_t)>=x_t(n_t+1), where x_t=2^A_t/3^t. L9283 therefore supplies compatible centers and matched liabilities from this one unchanged bank. No continuation past that stopped domain, or payment of a later unrestricted binary body, is asserted."
status: proved
tier: 0
depends_on: ["L12832", "L9332", "L9283"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:57:03Z
---

# Stopped payment for low-complexity binary bodies

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12833_low_complexity_stopped_payment/_proof|_proof]]: Exact argument, dependency roles, controls and limits of the stated result.

***

Let m>=3 be an odd positive Collatz original. Parse its actual odd orbit into maximal initial blocks 12112 and 11212 of valuations of 3n+1, labelled 1 and 0 respectively. Suppose every finite prefix w of this block-digit word satisfies p_w(h)<=h+1 for each 1<=h<=len(w). Put J=floor(log2 m), Ncap=max(5,2+floor(log2(128(m+3)+1))) and K=3(m+3)+45(Ncap+1)+8J+12. The initial body is finite. Follow its first incompatible odd edge, then its maximal falling tail and at most one following valuation-1 edge, stopping at 1 if reached. At every prefix t of this stopped path, K-t-8floor(log2 n_t)>=x_t(n_t+1), where x_t=2^A_t/3^t. L9283 therefore supplies compatible centers and matched liabilities from this one unchanged bank. No continuation past that stopped domain, or payment of a later unrestricted binary body, is asserted.

## Standing and evidence

The [proof](_proof.md) is author-recorded, tier 0. No independent review or Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/evidence/_index|The exact executable evidence]] checks the retained finite witnesses; the general conclusions depend on the written argument.

## Roadmap

The stated proposition is closed at author-recorded scope. [[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/_index|The native-exclusion and original-bank applications]] retain their separate open obligations.
