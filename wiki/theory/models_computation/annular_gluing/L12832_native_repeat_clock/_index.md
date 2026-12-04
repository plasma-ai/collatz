---
name: theory/models_computation/annular_gluing/L12832_native_repeat_clock
title: "Native repeat delay and finite complexity clocks"
desc: "Repeated factors of one positive integer native path force a source-height bound; low finite complexity gives an explicit clock."
tags: []
sources: []
id: "L12832"
statement: "Let P>Q>=2 be coprime, R=P-Q and lambda=P/Q. Let one positive integer y=y_0 follow a binary word w of length L by Q y_(i+1)=P y_i+R e_i with every state integral. Equal length-h factors at 0<=s<s_prime and s_prime+h<=L satisfy Q^h | (y_(s_prime)-y_s), P^h | (y_(s_prime+h)-y_(s+h)) and Q^(h+s_prime)<(y+1)P^s_prime. If p_w(h), the number of distinct length-h factors, is at most an integer a and L>=h+a, then y+1>Q^h/lambda^a. In particular, if h=floor((L-1)/2)>=1 and p_w(h)<=h+1, (y+1)P^(h+1)>Q^(2h+1). For (P,Q)=(9,8),(243,128),(2187,2048), this implies y+1>2^(L/2) when L>=6; for 243/128 it implies y+1>2^L when L>=4, and for 2187/2048 when L>=3. An infinite positive integer native word has liminf_(h->infinity) p(h)/h at least log(Q)/log(lambda)."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:57:03Z
---

# Native repeat delay and finite complexity clocks

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12832_native_repeat_clock/_proof|_proof]]: Exact argument, dependency roles, controls and limits of the stated result.

***

Let P>Q>=2 be coprime, R=P-Q and lambda=P/Q. Let one positive integer y=y_0 follow a binary word w of length L by Q y_(i+1)=P y_i+R e_i with every state integral. Equal length-h factors at 0<=s<s_prime and s_prime+h<=L satisfy Q^h | (y_(s_prime)-y_s), P^h | (y_(s_prime+h)-y_(s+h)) and Q^(h+s_prime)<(y+1)P^s_prime. If p_w(h), the number of distinct length-h factors, is at most an integer a and L>=h+a, then y+1>Q^h/lambda^a. In particular, if h=floor((L-1)/2)>=1 and p_w(h)<=h+1, (y+1)P^(h+1)>Q^(2h+1). For (P,Q)=(9,8),(243,128),(2187,2048), this implies y+1>2^(L/2) when L>=6; for 243/128 it implies y+1>2^L when L>=4, and for 2187/2048 when L>=3. An infinite positive integer native word has liminf_(h->infinity) p(h)/h at least log(Q)/log(lambda).

## Standing and evidence

The [proof](_proof.md) is author-recorded, tier 0. No independent review or Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/evidence/_index|The exact executable evidence]] checks the retained finite witnesses; the general conclusions depend on the written argument.

## Roadmap

The stated proposition is closed at author-recorded scope. [[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/_index|The native-exclusion and original-bank applications]] retain their separate open obligations.
