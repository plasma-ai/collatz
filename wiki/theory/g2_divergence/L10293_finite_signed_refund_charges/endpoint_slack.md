---
name: theory/g2_divergence/L10293_finite_signed_refund_charges/endpoint_slack
title: "Why endpoint upper bounds need an increment correction"
desc: "An original full-pd cycle window refutes an uncorrected difference-of-upper-bounds charge and isolates the certified slack needed by the refit."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T19:50:00Z
---

# Why endpoint upper bounds need an increment correction

***

From W_N<=Phi_N one cannot infer W_B-W_A<=Phi_B-Phi_A. Even a uniformly
bounded family of valid normalized predictor energies does not repair
that implication without an approximation guarantee.

On the original source 1 choose h_2=1+4s and h_4=1-s^2. The complete
energies are E_2(h_2)=93 and E_4(h_4)=10. Use h_N=1-s^2 for all other
N, giving a uniformly bounded family. At the full-pd even cuts 2 and 4,
Jensen gives W_2<=log integral b_2=log 5, and W_4>=0. Thus

    W_4-W_2>=-log 5>log(10/93)=log E_4(h_4)-log E_2(h_2).

No density row was removed. The true algebra is
Delta W=Delta log A+sigma_A-sigma_B, with sigma=log A-W>=0.
The [finite refit proof](_proof.md) controls sigma_A by a summable certified
tolerance before using Delta log A as a charge. This repairs validity
of the charge, while leaving its cumulative arithmetic bound open.
