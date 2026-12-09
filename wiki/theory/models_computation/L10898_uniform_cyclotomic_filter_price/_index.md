---
name: theory/models_computation/L10898_uniform_cyclotomic_filter_price
title: "Uniform price for growing cyclotomic filters"
desc: "Distinct cyclotomic factors have subexponential coefficient price and an explicit positive-source evaluation bound."
tags: []
sources: []
id: L10898
statement: |
  Let P=X^a product_(n in I) Phi_n(X), a>=0, I a finite set of
  distinct positive integers. Put h=deg P>=1, k=|I|, H=||P||_1 and
  H_lambda=sum_i |P_i|lambda^i for lambda>1. Then k<=2h^(2/3),
  log H<=2sqrt(2kh)<=4h^(5/6), P(lambda)>=lambda^h exp(-2k/log lambda),
  and H_lambda<=lambda^h exp(2k/log lambda). Logs are natural. If a single
  positive integer y_0 supplies integral endpoints of
  q y_(i+1)=p y_i+(p-q)b_i through h+J, with coprime p>q>=2,
  lambda=p/q, binary b_i, and P(S)b_j=0 for 0<=j<J, then
  log y_0+(h+J)log lambda>2k/log lambda+2sqrt(2kh) implies N=P(S)y_0>0,
  q^J divides N, and log(y_0+1)>=J log q-h log lambda-2k/log lambda.
  For k=0 all terms involving k are zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:54:28Z
updated: 2026-12-09T08:08:24Z
---

# Uniform price for growing cyclotomic filters

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10898_uniform_cyclotomic_filter_price/_proof|_proof]]: Distinct cyclotomic factors have subexponential coefficient price and an explicit positive-source evaluation bound.

***

**Statement.** Let P=X^a product_(n in I) Phi_n(X), a>=0, I a finite set of distinct positive integers. Put h=deg P>=1, k=|I|, H=||P||_1 and H_lambda=sum_i |P_i|lambda^i for lambda>1. Then k<=2h^(2/3), log H<=2sqrt(2kh)<=4h^(5/6), P(lambda)>=lambda^h exp(-2k/log lambda), and H_lambda<=lambda^h exp(2k/log lambda). Logs are natural. If a single positive integer y_0 supplies integral endpoints of q y_(i+1)=p y_i+(p-q)b_i through h+J, with coprime p>q>=2, lambda=p/q, binary b_i, and P(S)b_j=0 for 0<=j<J, then log y_0+(h+J)log lambda>2k/log lambda+2sqrt(2kh) implies N=P(S)y_0>0, q^J divides N, and log(y_0+1)>=J log q-h log lambda-2k/log lambda. For k=0 all terms involving k are zero.

The [proof](_proof.md) includes the endpoint consumer. [[theory/models_computation/L10899_quadratic_binary_recurrence_rigidity/_index|Quadratic rigidity]] is a restricted supplier; arbitrary words need a further argument.

**Verification.** Author-recorded, tier 0; no independent review or
Lean proof is claimed. The finite checks are described in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the deterministic evidence index]]. From the
repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite checks do
not replace a proof or construct an infinite ordinary source.

## Roadmap

The stated subexponential cyclotomic coefficient price and positive-source evaluation bound are closed at author standing (tier 0; no independent review or Lean formalization). Supplying cyclotomic or general useful annihilators beyond the quadratic length threshold of [[theory/models_computation/L10899_quadratic_binary_recurrence_rigidity/_index|L10899]] remains open.
