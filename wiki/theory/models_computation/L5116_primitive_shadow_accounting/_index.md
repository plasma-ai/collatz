---
name: theory/models_computation/L5116_primitive_shadow_accounting
title: "Primitive negative-shadow accounting"
desc: "Exact score loss and the absence of primitive cancellation or cofactor savings when a nonintegral shadow is anchored."
tags: []
sources: []
id: L5116
statement: "Let -B/D be a negative rational obtained from -1 by a finite literal inverse shortcut word for T(n)=n/2 (even) and (3n+1)/2 (odd), written primitively. Then D is a power of three and B>=D. On any matched forward step for a positive integer n with d=v2(Dn+B)>=1, put U=2^d D/(D+B). The reduced pair (Dprime,Bprime) satisfies dprime=d-1 and U/Uprime=(2D+B)/(D+B) on an even step and (D+3B)/(D+B) on an odd step. On an odd step Dprime=D/3 if D>1 and Dprime=1 if D=1. Moreover for any actual prefix n_t=(3^h n_0+C)/2^t and any such local pair with D>1, its anchored pair (3^h D,DC+2^t B) is primitive and has the same evaluated odd cofactor at n_0 as (D,B) has at n_t."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T13:13:18Z
updated: 2026-10-26T13:28:19Z
---

# Primitive negative-shadow accounting

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5116_primitive_shadow_accounting/_proof|_proof]]: Primitive inverse words, forward score ratios, and an anchored form with no ternary cancellation.

***

The statement concerns literal inverse words; arbitrary primitive pairs
with B>=D need not have the same forward-language property. The
[proof](_proof.md) establishes the local identities and the anchored
cofactor formula for one positive integer. The result is author-recorded,
tier 0, without independent verification.

The [[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/_index|switching-budget sketch]]
uses the odd-step loss but still lacks a cumulative payment for shadow
changes. The result supplies no bound on that payment.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence/main.py

The shared evidence tests exact rational cocycles, prefix anchoring,
literal realizations and full control cycles. Its finite scope is
described on the research evidence page; the universal result rests on
the proof.

## Roadmap

The stated identities and absence of cancellation are proved at author
standing. A global word-dependent switching bound remains open.
